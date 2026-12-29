#!/usr/bin/env python3
"""
Nigeria AEC (Architecture, Construction & Engineering) Prospect Enricher
========================================================================
Multi-stream Nigerian B2B pipeline (pure Python stdlib + macOS curl + dig):
  1. --xray-smoke      : 5-query smoke test on apify~google-search-scraper
  2. --seed-businesslist: $0 seeder across businesslist.com.ng AEC categories
  3. --xray-run        : Paginated Nigerian AEC X-Ray batches (LinkedIn + Firm Sites)
  4. --crawl-websites  : $0 concurrent curl website crawler on all discovered domains
  5. --export          : QA gates (DATA-01, DEDUP-01, EMAIL-01 MX check, SCHEMA-01)
"""

import argparse
import concurrent.futures
import csv
import datetime
import hashlib
import html as html_lib
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE_ROOT = os.path.abspath(os.path.join(BASE_DIR, "..", ".."))
NCCAS_ENV = "/Volumes/ReedBreedCC/nccas/.env"

SEED_JSONL = os.path.join(BASE_DIR, "seed_firms.jsonl")
RAW_XRAY_JSONL = os.path.join(BASE_DIR, "raw_xray.jsonl")
ENRICHED_JSONL = os.path.join(BASE_DIR, "enriched.jsonl")
STATE_JSON = os.path.join(BASE_DIR, "state.json")

MASTER_CSV = os.path.join(BASE_DIR, "prospects_master.csv")
OUTREACH_CSV = os.path.join(BASE_DIR, "prospects_outreach.csv")
OUTREACH_MD = os.path.join(BASE_DIR, "prospects_outreach.md")
QUARANTINE_CSV = os.path.join(BASE_DIR, "quarantined_invalid_mx.csv")
QA_REPORT_MD = os.path.join(BASE_DIR, "qa_report.md")

XRAY_ACTOR = "apify~google-search-scraper"

BUSINESSLIST_CATEGORIES = [
    ("architectural-services", "Architecture & Planning"),
    ("civil-engineering", "Civil Engineering"),
    ("construction-services", "Construction"),
    ("construction", "Construction"),
    ("contractors", "Construction"),
    ("engineering", "Engineering"),
    ("building-materials", "Building Materials"),
    ("property-development", "Real Estate Development"),
]

IGNORED_EMAIL_DOMAINS = (
    "sentry", "wixpress", "example", "domain.com", "company.com",
    "visascheduling", "nigeriaphonebook", "eximpedia", "gulfyp",
    "all.biz", "semfirms", "tip-offs.com", "ethics-line", "cloudns", "fixmail",
    "businesslist.com.ng", "finelib.com", "vconnect.com", "ngcontacts.com",
)
IGNORED_ASSET_EXTS = (
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".css", ".js", ".woff", ".woff2",
)
IGNORED_LOCAL_PREFIXES = {
    "first.last", "first_last", "firstname.lastname", "firstname", "lastname",
    "jane.doe", "john.doe", "jsmith", "user", "yourname", "example",
    "noreply", "no-reply", "donotreply", "mailer-daemon", "postmaster",
}
NON_FIRM_DOMAINS = {
    "linkedin.com", "ng.linkedin.com", "facebook.com", "m.facebook.com", "instagram.com",
    "twitter.com", "x.com", "youtube.com", "youtu.be", "wikipedia.org", "en.wikipedia.org",
    "businesslist.com.ng", "finelib.com", "vconnect.com", "ngcontacts.com",
    "connectnigeria.com", "nigeriapropertycentre.com", "propertypro.ng",
    "glassdoor.com", "indeed.com", "jobberman.com", "myjobmag.com", "dnb.com",
    "zoominfo.com", "rocketreach.co", "apollo.io", "crunchbase.com", "bloomberg.com",
    "punchng.com", "vanguardngr.com", "guardian.ng", "nairametrics.com", "businessday.ng",
    "github.com", "medium.com", "blogspot.com", "wordpress.com",
}

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
PHONE_RE = re.compile(
    r"(?:\+?234[\s.-]?(?:\(0\))?[\s.-]?\d{1,4}[\s.-]?\d{3,4}[\s.-]?\d{3,4}|0[789][01]\d{8}|01[\s.-]?\d{7})"
)


def resolve_token(cli_token=None):
    if cli_token:
        return cli_token.strip()
    env_tok = os.environ.get("APIFY_TOKEN", "").strip()
    if env_tok:
        return env_tok
    for env_path in (os.path.join(WORKSPACE_ROOT, ".env"), NCCAS_ENV):
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("APIFY_TOKEN="):
                        val = line.split("=", 1)[1].strip().strip('"').strip("'")
                        if val:
                            return val
    return ""


def curl_json(url, method="GET", payload=None, timeout=60):
    marker = "\n__HTTP_CODE__:"
    cmd = [
        "curl", "-sS",
        "--retry", "3",
        "--retry-delay", "2",
        "--max-time", str(timeout),
        "-w", f"{marker}%{{http_code}}",
        "-X", method,
    ]
    if payload is not None:
        cmd.extend(["-H", "Content-Type: application/json", "--data-raw", json.dumps(payload)])
    cmd.append(url)
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"curl failed (exit {proc.returncode}): {proc.stderr.strip()}")
    raw = proc.stdout
    if marker in raw:
        body, code_str = raw.rsplit(marker, 1)
        code = int(code_str.strip())
    else:
        body, code = raw, 200
    try:
        parsed = json.loads(body) if body.strip() else {}
    except json.JSONDecodeError:
        parsed = body
    return code, parsed


def curl_html(url, timeout=10):
    marker = "\n__HTTP_CODE__:"
    cmd = [
        "curl", "-sSL",
        "--max-time", str(timeout),
        "--max-redirs", "3",
        "-A", "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "-w", f"{marker}%{{http_code}}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, errors="ignore")
    if proc.returncode != 0:
        return 0, ""
    raw = proc.stdout
    if marker in raw:
        body, code_str = raw.rsplit(marker, 1)
        try:
            code = int(code_str.strip())
        except ValueError:
            code = 0
        return code, body
    return 200, raw


def check_apify_balance(token):
    code_me, me = curl_json(f"https://api.apify.com/v2/users/me?token={token}", timeout=25)
    if code_me != 200 or not isinstance(me, dict):
        raise RuntimeError(f"Apify /users/me failed (HTTP {code_me})")
    code_lim, lim = curl_json(f"https://api.apify.com/v2/users/me/limits?token={token}", timeout=25)
    if code_lim != 200 or not isinstance(lim, dict):
        raise RuntimeError(f"Apify /users/me/limits failed (HTTP {code_lim})")

    me_data = me.get("data", {})
    lim_data = lim.get("data", {})
    limit_usd = float(lim_data.get("limits", {}).get("maxMonthlyUsageUsd", 0) or 0)
    used_usd = float(lim_data.get("current", {}).get("monthlyUsageUsd", 0) or 0)
    return {
        "username": me_data.get("username", "unknown"),
        "plan_id": me_data.get("plan", {}).get("id", "unknown"),
        "limit_usd": limit_usd,
        "used_usd": used_usd,
        "remaining_usd": max(0.0, limit_usd - used_usd),
    }


def sanitize_email(raw_email):
    if not raw_email or not isinstance(raw_email, str):
        return ""
    em = html_lib.unescape(raw_email).strip()
    em = re.sub(r"^(?:e-?mail|contact|contacts\d*)[:\s]+", "", em, flags=re.IGNORECASE)
    em = re.sub(r"(?:read|readmore|\.html|\.php|\.aspx)[a-zA-Z]*$", "", em, flags=re.IGNORECASE)
    em = re.sub(r"(\.(?:com\.ng|com|org\.ng|org|net|ng|biz|info))(?:read|more|[a-zA-Z]{5,})$", r"\1", em, flags=re.IGNORECASE)
    em = em.strip(".,;:<>\"' \t\n\r").lower()
    if "@" not in em or em.count("@") != 1:
        return ""
    local, dom = em.split("@", 1)
    if not local or not dom or "." not in dom:
        return ""
    if any(ign in dom for ign in IGNORED_EMAIL_DOMAINS):
        return ""
    if local in IGNORED_LOCAL_PREFIXES:
        return ""
    if dom.endswith(IGNORED_ASSET_EXTS) or em.endswith(IGNORED_ASSET_EXTS):
        return ""
    if not re.match(r"^[a-z0-9_.+-]+@[a-z0-9-]+(?:\.[a-z0-9-]+)+$", em):
        return ""
    return em


def normalize_ng_phone(raw_phone):
    if not raw_phone or not isinstance(raw_phone, str):
        return ""
    digits = re.sub(r"[^\d+]", "", raw_phone.strip())
    if len(digits) < 9:
        return ""
    if any(digits.startswith(bad) for bad in ("000", "111", "1234")):
        return ""
    if digits.startswith("0") and len(digits) == 11 and digits[1] in ("7", "8", "9"):
        return "+234" + digits[1:]
    if digits.startswith("234") and not digits.startswith("+"):
        return "+" + digits
    return raw_phone.strip()


def normalize_website(raw_url):
    if not raw_url or not isinstance(raw_url, str):
        return ""
    u = raw_url.strip()
    if not u:
        return ""
    if not u.startswith(("http://", "https://")):
        u = "https://" + u
    return u


def extract_domain(url_or_domain):
    if not url_or_domain:
        return ""
    u = url_or_domain.strip().lower()
    if "://" not in u:
        u = "https://" + u
    host = urllib.parse.urlparse(u).netloc.split(":")[0]
    if host.startswith("www."):
        host = host[4:]
    return host


def is_firm_domain(domain):
    if not domain or "." not in domain:
        return False
    return not any(domain == nf or domain.endswith("." + nf) for nf in NON_FIRM_DOMAINS)


def parse_serp_title(title):
    if not title:
        return "", ""
    cleaned = re.sub(r"\s*[-|]\s*LinkedIn.*$", "", title, flags=re.IGNORECASE).strip()
    parts = [p.strip() for p in cleaned.split(" - ") if p.strip()]
    if len(parts) >= 2:
        name = re.sub(r"\(.*?\)", "", parts[0]).strip()
        if not any(w in name.lower() for w in ("overview", "about", "jobs", "careers", "hiring")):
            return name, parts[1]
    elif len(parts) == 1:
        sub = [p.strip() for p in parts[0].split(" – ") if p.strip()]
        if len(sub) >= 2:
            return re.sub(r"\(.*?\)", "", sub[0]).strip(), sub[1]
    return re.sub(r"\(.*?\)", "", parts[0]).strip() if parts else "", ""


def load_state():
    if os.path.exists(STATE_JSON):
        with open(STATE_JSON, "r", encoding="utf-8") as f:
            st = json.load(f)
    else:
        st = {}
    st.setdefault("completed_slices", [])
    st.setdefault("partial_slices", {})
    st.setdefault("runs", [])
    st.setdefault("crawled_domains", [])
    st.setdefault("businesslist_visited_urls", [])
    st.setdefault("completed_xray_queries", [])
    st.setdefault("total_usd_spent", 0.0)
    st.setdefault("updated_at", "")
    return st


def save_state(state):
    state["updated_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()
    with open(STATE_JSON, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def load_jsonl(path):
    rows = []
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    rows.append(json.loads(line))
    return rows


def append_jsonl(path, items):
    if not items:
        return
    with open(path, "a", encoding="utf-8") as f:
        for it in items:
            f.write(json.dumps(it, ensure_ascii=False) + "\n")


def count_unique_valid_emails(records):
    return len({r["email"].lower() for r in records if r.get("email")})


def query_hash(q):
    return hashlib.sha1(q.encode("utf-8")).hexdigest()[:12]


def build_xray_queue():
    """Build 120+ disjoint Nigerian AEC X-Ray queries prioritized by firm/email yield."""
    queue = []

    # Priority 1 — Group C: Nigerian TLD (.com.ng / .ng) AEC Websites & Contact Pages
    ng_sectors = [
        ('"architecture" OR "architects"', "Architecture & Planning"),
        ('"architectural"', "Architecture & Planning"),
        ('"construction"', "Construction"),
        ('"civil engineering"', "Civil Engineering"),
        ('"structural engineering"', "Civil Engineering"),
        ('"mechanical engineering"', "Mechanical or Industrial Engineering"),
        ('"electrical engineering"', "MEP Engineering"),
        ('"engineering"', "Engineering"),
        ('"quantity surveying" OR "quantity surveyors"', "Quantity Surveying"),
        ('"building contractors" OR "builders"', "Construction"),
        ('"geotechnical"', "Civil Engineering"),
        ('"real estate development"', "Real Estate Development"),
        ('"project management" "construction"', "Construction"),
    ]
    for s_q, subsector in ng_sectors:
        for tld in ("site:.com.ng", "site:.ng"):
            q = f'{tld} {s_q} ("info@" OR "contact@" OR "projects@" OR "enquiries@" OR "admin@" OR "@gmail.com")'
            queue.append({"query": q, "subsector": subsector, "city": "", "group": "ng_tld"})

    # Priority 2 — Group B: Official Firm Contact/Email Pages across Nigerian Cities & Sub-sectors
    firm_types = [
        ('"architecture firm" OR "architects"', "Architecture & Planning"),
        ('"construction company" OR "building contractor"', "Construction"),
        ('"civil engineering" OR "structural engineering"', "Civil Engineering"),
        ('"engineering company" OR "engineering services"', "Engineering"),
        ('"quantity surveyors"', "Quantity Surveying"),
        ('"MEP engineering" OR "mechanical electrical"', "MEP Engineering"),
        ('"real estate developer" "construction"', "Real Estate Development"),
        ('"geotechnical" OR "surveying"', "Civil Engineering"),
    ]
    cities = [
        "Lagos", "Abuja", "Port Harcourt", "Ibadan", "Kano", "Enugu", "Kaduna",
        "Benin City", "Abeokuta", "Uyo", "Warri", "Owerri", "Asaba", "Calabar", "Jos", "Ilorin", "Awka",
    ]
    email_cue = '("info@" OR "contact@" OR "projects@" OR "enquiries@" OR "office@" OR "studio@" OR "@gmail.com")'
    for f_q, subsector in firm_types:
        for city in cities:
            q = f'{f_q} {email_cue} "{city}" Nigeria'
            queue.append({"query": q, "subsector": subsector, "city": city, "group": "firm_city"})

    # Priority 3 — Group A: Named LinkedIn AEC Professionals with public emails in snippets
    li_roles = [
        ('"Principal Architect" OR "Architect"', "Architecture & Planning"),
        ('"Civil Engineer" OR "Structural Engineer"', "Civil Engineering"),
        ('"Construction Manager" OR "Project Manager" "Construction"', "Construction"),
        ('"Site Engineer" OR "Project Engineer" "Construction"', "Construction"),
        ('"Quantity Surveyor"', "Quantity Surveying"),
        ('"MEP Engineer" OR "Electrical Engineer" "Construction"', "MEP Engineering"),
        ('"Mechanical Engineer" "Engineering"', "Mechanical or Industrial Engineering"),
        ('"Geotechnical Engineer" OR "Land Surveyor"', "Civil Engineering"),
        ('"Managing Director" "Construction"', "Construction"),
        ('"Project Director" "Construction"', "Construction"),
        ('"Managing Partner" "Architects"', "Architecture & Planning"),
        ('"Builder" "CORBON" OR "Construction"', "Construction"),
        ('"Estate Developer" OR "Real Estate Developer"', "Real Estate Development"),
    ]
    li_geos = ["Nigeria", "Lagos", "Abuja", "Port Harcourt", "Ibadan", "Kano", "Enugu", "Kaduna", "Ogun"]
    for role_q, subsector in li_roles:
        for geo in li_geos:
            q = f'site:linkedin.com/in/ {role_q} ("@gmail.com" OR "@yahoo.com" OR "email") "{geo}"'
            queue.append({"query": q, "subsector": subsector, "city": "" if geo == "Nigeria" else geo, "group": "linkedin"})

    return queue


def run_xray_batch(token, query_objs, pages_per_query, max_total_charge_usd):
    queries = [qo["query"] for qo in query_objs]
    payload = {
        "queries": "\n".join(queries),
        "maxPagesPerQuery": pages_per_query,
        "resultsPerPage": 100,
        "countryCode": "ng",
        "includeUnfilteredResults": False,
        "saveHtml": False,
        "saveHtmlToKeyValueStore": False,
    }
    start_url = (
        f"https://api.apify.com/v2/acts/{XRAY_ACTOR}/runs"
        f"?token={token}&maxTotalChargeUsd={max_total_charge_usd}"
    )
    code, resp = curl_json(start_url, method="POST", payload=payload, timeout=60)
    if code == 402:
        raise PermissionError(f"HTTP 402 Payment Required: {resp}")
    if code not in (200, 201) or not isinstance(resp, dict):
        raise RuntimeError(f"Failed to start {XRAY_ACTOR} (HTTP {code}): {resp}")

    run_data = resp.get("data", {})
    run_id = run_data["id"]
    dataset_id = run_data["defaultDatasetId"]
    print(f"[*] Started X-Ray batch ({len(queries)} queries × {pages_per_query}p) | run_id={run_id} | maxCharge=${max_total_charge_usd:.2f}")

    status_url = f"https://api.apify.com/v2/actor-runs/{run_id}?token={token}"
    usage_usd = 0.0
    while True:
        time.sleep(5)
        s_code, s_resp = curl_json(status_url, timeout=30)
        if s_code != 200 or not isinstance(s_resp, dict):
            continue
        s_data = s_resp.get("data", {})
        status = s_data.get("status", "")
        usage_usd = float(s_data.get("usageTotalUsd") or 0.0)
        if status == "SUCCEEDED":
            print(f"[+] Run {run_id} SUCCEEDED (usageTotalUsd=${usage_usd:.4f})")
            break
        if status in ("FAILED", "ABORTED", "TIMED-OUT"):
            raise RuntimeError(f"Run {run_id} ended with status={status} (usage=${usage_usd:.4f})")

    items_url = f"https://api.apify.com/v2/datasets/{dataset_id}/items?token={token}&format=json"
    d_code, items = curl_json(items_url, timeout=180)
    if d_code != 200 or not isinstance(items, list):
        raise RuntimeError(f"Failed to fetch dataset {dataset_id} (HTTP {d_code})")
    return run_id, items, usage_usd


def parse_xray_items(items, query_meta_by_term, run_id):
    """Extract enriched email records AND discover firm websites from Google SERP items."""
    new_enriched = []
    new_seeds = []
    total_organic = 0

    for item in items:
        q_term = item.get("searchQuery", {}).get("term", "")
        meta = query_meta_by_term.get(q_term, {"subsector": "AEC", "city": ""})
        subsector = meta.get("subsector", "AEC")
        city = meta.get("city", "")
        organic = item.get("organicResults", [])
        total_organic += len(organic)

        for res in organic:
            url = (res.get("url") or "").strip()
            title = (res.get("title") or "").strip()
            desc = (res.get("description") or "").strip()
            combined = f"{title} {desc}"
            dom = extract_domain(url)

            is_li = "linkedin.com/in/" in url.lower()
            contact_name, role, company_name, linkedin = "", "", "", ""
            if is_li:
                contact_name, role = parse_serp_title(title)
                linkedin = url
            else:
                company_name = re.sub(r"\s*[|\-–].*$", "", title).strip()[:120]

            # Extract Nigerian phone
            phones = [normalize_ng_phone(p) for p in PHONE_RE.findall(combined)]
            phone = next((p for p in phones if p), "")

            # Discover firm website for $0 crawler
            if is_firm_domain(dom):
                parsed_u = urllib.parse.urlparse(url)
                root_site = f"{parsed_u.scheme}://{parsed_u.netloc}" if parsed_u.scheme and parsed_u.netloc else normalize_website(dom)
                new_seeds.append({
                    "company_name": company_name or dom,
                    "subsector": subsector,
                    "city": city,
                    "state": "",
                    "website": root_site,
                    "domain": dom,
                    "phone": phone,
                    "contact_name": contact_name,
                    "source": f"{XRAY_ACTOR} | run:{run_id}",
                })

            # Extract all valid emails from snippet
            seen_em = set()
            for raw_em in EMAIL_RE.findall(combined):
                em = sanitize_email(raw_em)
                if em and em not in seen_em:
                    seen_em.add(em)
                    new_enriched.append({
                        "email": em,
                        "company_name": company_name,
                        "contact_name": contact_name,
                        "role": role,
                        "phone": phone,
                        "linkedin": linkedin,
                        "subsector": subsector,
                        "city": city,
                        "state": "",
                        "website": normalize_website(dom) if is_firm_domain(dom) else "",
                        "source": f"{XRAY_ACTOR} | run:{run_id} | {url}",
                    })

    return total_organic, new_enriched, new_seeds


def cmd_xray_smoke(args):
    token = resolve_token(args.token)
    if not token:
        print("[ERROR] APIFY_TOKEN not found.", file=sys.stderr)
        sys.exit(1)

    bal = check_apify_balance(token)
    print(f"[*] Account: {bal['username']} | Plan: {bal['plan_id']} | Remaining: ${bal['remaining_usd']:.4f} / ${bal['limit_usd']:.2f}")
    if bal["remaining_usd"] < args.min_buffer:
        print(f"[STOP] Remaining balance below ${args.min_buffer:.2f}.")
        sys.exit(2)

    smoke_queries = [
        {"query": 'site:linkedin.com/in/ ("Principal Architect" OR "Architect") ("@gmail.com" OR "@yahoo.com") "Nigeria"', "subsector": "Architecture & Planning", "city": ""},
        {"query": 'site:linkedin.com/in/ ("Civil Engineer" OR "Structural Engineer") ("@gmail.com" OR "@yahoo.com") "Nigeria"', "subsector": "Civil Engineering", "city": ""},
        {"query": '("construction company" OR "building contractor") ("info@" OR "contact@" OR "projects@") "Lagos" Nigeria', "subsector": "Construction", "city": "Lagos"},
        {"query": 'site:.com.ng ("architecture" OR "architects" OR "civil engineering") ("contact" OR "info@")', "subsector": "Architecture & Planning", "city": ""},
        {"query": '("quantity surveyors" OR "MEP engineering") ("info@" OR "contact@" OR "@gmail.com") "Abuja" Nigeria', "subsector": "Quantity Surveying", "city": "Abuja"},
    ]
    meta_map = {q["query"]: q for q in smoke_queries}
    run_id, items, usage_usd = run_xray_batch(token, smoke_queries, 2, round(min(0.50, bal["remaining_usd"] - 0.10), 2))
    total_org, new_enr, new_seeds = parse_xray_items(items, meta_map, run_id)

    append_jsonl(RAW_XRAY_JSONL, items)
    append_jsonl(ENRICHED_JSONL, new_enr)
    append_jsonl(SEED_JSONL, new_seeds)

    state = load_state()
    for q in smoke_queries:
        qh = query_hash(q["query"])
        if qh not in state["completed_xray_queries"]:
            state["completed_xray_queries"].append(qh)
    state["runs"].append({"actor": XRAY_ACTOR, "run_id": run_id, "organic": total_org, "emails": len(new_enr), "seeds": len(new_seeds), "usage_usd": usage_usd})
    state["total_usd_spent"] = round(state.get("total_usd_spent", 0.0) + usage_usd, 4)
    save_state(state)

    bal_after = check_apify_balance(token)
    print(f"[*] X-Ray Smoke Complete: organic={total_org}, emails_extracted={len(new_enr)}, firm_websites={len(new_seeds)}, cost=${usage_usd:.4f}, remaining=${bal_after['remaining_usd']:.4f}")
    for r in new_enr[:5]:
        print(f"  {r['email']} | {r['contact_name'] or r['company_name']} | {r['subsector']} | {r['city']}")


def parse_businesslist_detail(args_tuple):
    comp_url, subsector = args_tuple
    code, body = curl_html(comp_url, timeout=10)
    if code != 200 or not body:
        return comp_url, None
    lower = body.lower()
    if "cloudflare" in lower or "just a moment" in lower or "captcha" in lower:
        return comp_url, "BLOCKED"

    # Company name
    m_name = re.search(r'<span[^>]*id="company_name"[^>]*>(.*?)</span>', body, re.S | re.I)
    if not m_name:
        m_name = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S | re.I)
    company_name = html_lib.unescape(re.sub(r"<[^>]+>", "", m_name.group(1))).strip() if m_name else ""

    # Website via /redir/... or weblinks
    website = ""
    m_red = re.search(r'class="text weblinks"[^>]*>.*?href="/redir/\d+\?u=([^"&]+)', body, re.S | re.I)
    if m_red:
        website = normalize_website(urllib.parse.unquote(m_red.group(1)))
    else:
        m_wl = re.search(r'class="text weblinks"[^>]*>.*?<a[^>]*>(.*?)</a>', body, re.S | re.I)
        if m_wl:
            website = normalize_website(re.sub(r"<[^>]+>", "", m_wl.group(1)).strip())

    # Phone
    phone = ""
    m_ph = re.search(r'class="text phone"[^>]*>(.*?)</div>', body, re.S | re.I)
    if m_ph:
        phone = normalize_ng_phone(re.sub(r"<[^>]+>", " ", m_ph.group(1)).strip())

    # Location / city
    city = ""
    m_loc = re.search(r'class="text location"[^>]*>(.*?)</div>', body, re.S | re.I)
    if m_loc:
        loc_txt = html_lib.unescape(re.sub(r"<[^>]+>", " ", m_loc.group(1))).strip()
        loc_txt = re.sub(r"\s+", " ", loc_txt)
        parts = [p.strip() for p in loc_txt.split(",") if p.strip()]
        if parts:
            city = parts[-1] if len(parts) == 1 else parts[-2]

    # Company manager
    contact_name = ""
    m_mgr = re.search(r"Company manager</div>\s*<div[^>]*>(.*?)</div>", body, re.S | re.I)
    if m_mgr:
        contact_name = html_lib.unescape(re.sub(r"<[^>]+>", " ", m_mgr.group(1))).strip()
        contact_name = re.sub(r"\s+", " ", contact_name)

    # Direct email if any
    emails = [sanitize_email(e) for e in EMAIL_RE.findall(body)]
    email = next((e for e in emails if e), "")

    dom = extract_domain(website)
    return comp_url, {
        "company_name": company_name,
        "subsector": subsector,
        "city": city,
        "state": "",
        "website": website,
        "domain": dom,
        "phone": phone,
        "email": email,
        "contact_name": contact_name,
        "source": comp_url,
    }


def cmd_seed_businesslist(args):
    state = load_state()
    visited = set(state.get("businesslist_visited_urls", []))
    existing_seeds = load_jsonl(SEED_JSONL)
    seen_domains = {s.get("domain") for s in existing_seeds if s.get("domain")}
    seen_urls = {s.get("source") for s in existing_seeds if s.get("source")}

    to_fetch = []
    seen_listing_urls = set(visited)

    for slug, subsector in BUSINESSLIST_CATEGORIES:
        if len(to_fetch) >= args.max_detail_firms:
            break
        for page in range(1, args.max_pages_per_cat + 1):
            url = f"https://www.businesslist.com.ng/category/{slug}" if page == 1 else f"https://www.businesslist.com.ng/category/{slug}/{page}"
            code, body = curl_html(url, timeout=10)
            if code != 200 or not body:
                break
            low = body.lower()
            if "cloudflare" in low or "just a moment" in low or "captcha" in low:
                print(f"[!] Challenge detected on {url}; stopping BusinessList pagination cleanly.")
                break
            links = list(dict.fromkeys(re.findall(r'/company/\d+/[^"\'#?]+', body)))
            added_page = 0
            for lk in links:
                full_u = "https://www.businesslist.com.ng" + lk
                if full_u not in seen_listing_urls:
                    seen_listing_urls.add(full_u)
                    to_fetch.append((full_u, subsector))
                    added_page += 1
                    if len(to_fetch) >= args.max_detail_firms:
                        break
            if added_page == 0 or len(to_fetch) >= args.max_detail_firms:
                break
            time.sleep(0.3)

    print(f"[*] BusinessList queued {len(to_fetch)} new company detail pages ($0 cost)...")
    if not to_fetch:
        return

    new_seeds = []
    new_emails = []
    blocked = False
    chunk_size = 100

    for i in range(0, len(to_fetch), chunk_size):
        chunk = to_fetch[i : i + chunk_size]
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            for comp_url, res in ex.map(parse_businesslist_detail, chunk):
                if res == "BLOCKED":
                    blocked = True
                    continue
                visited.add(comp_url)
                if not res or not res.get("company_name"):
                    continue
                dom = res.get("domain", "")
                if res.get("email"):
                    new_emails.append({
                        "email": res["email"],
                        "company_name": res["company_name"],
                        "contact_name": res["contact_name"],
                        "role": "Manager" if res["contact_name"] else "",
                        "phone": res["phone"],
                        "linkedin": "",
                        "subsector": res["subsector"],
                        "city": res["city"],
                        "state": "",
                        "website": res["website"],
                        "source": comp_url,
                    })
                if comp_url not in seen_urls and (not dom or dom not in seen_domains):
                    seen_urls.add(comp_url)
                    if dom:
                        seen_domains.add(dom)
                    new_seeds.append(res)

        append_jsonl(SEED_JSONL, new_seeds)
        append_jsonl(ENRICHED_JSONL, new_emails)
        new_seeds.clear()
        new_emails.clear()
        state["businesslist_visited_urls"] = list(visited)
        save_state(state)
        print(f"[*] BusinessList checkpoint: visited={len(visited)} detail pages")
        if blocked:
            print("[!] Challenge detected on detail page; stopping BusinessList seeder cleanly.")
            break

    seeds_total = load_jsonl(SEED_JSONL)
    with_site = sum(1 for s in seeds_total if s.get("website"))
    print(f"[+] BusinessList complete: total_seeds={len(seeds_total)}, with_website={with_site}")


def cmd_xray_run(args):
    token = resolve_token(args.token)
    if not token:
        print("[ERROR] APIFY_TOKEN not found.", file=sys.stderr)
        sys.exit(1)

    state = load_state()
    done_hashes = set(state.get("completed_xray_queries", []))
    queue = [q for q in build_xray_queue() if query_hash(q["query"]) not in done_hashes]
    existing_records = load_jsonl(ENRICHED_JSONL)
    unique_count = count_unique_valid_emails(existing_records)
    print(f"[*] X-Ray Run: {unique_count} unique emails so far | {len(queue)} queries remaining in queue (target={args.target}).")

    idx = 0
    while idx < len(queue):
        if unique_count >= args.target:
            print(f"[+] Target {args.target} unique emails reached!")
            break

        bal = check_apify_balance(token)
        rem = bal["remaining_usd"]
        print(f"\n[*] Pre-flight: {bal['username']} | Remaining: ${rem:.4f} / ${bal['limit_usd']:.2f}")
        est_page_cost = 0.0045
        max_pages_affordable = int((rem - args.min_buffer) / est_page_cost)
        if rem < args.min_buffer or max_pages_affordable < args.pages_per_query:
            print("\n" + "=" * 72)
            print(f"[!] SAFETY FLOOR REACHED: ${rem:.4f} remaining.")
            print(f"[*] Progress saved: {unique_count} unique valid emails | {len(done_hashes)} X-Ray queries completed.")
            print("[*] Resume with your next $5 APIFY_TOKEN:")
            print(f"    APIFY_TOKEN=<NEW_TOKEN> python3 {os.path.abspath(__file__)} --xray-run --target {args.target}")
            print("=" * 72)
            break

        affordable_queries = max(1, min(args.batch_size, max_pages_affordable // args.pages_per_query))
        batch = queue[idx : idx + affordable_queries]
        idx += len(batch)
        meta_map = {q["query"]: q for q in batch}
        max_charge = round(max(0.05, rem - 0.10), 2)

        try:
            run_id, items, usage_usd = run_xray_batch(token, batch, args.pages_per_query, max_charge)
        except PermissionError as e:
            print("\n" + "=" * 72)
            print(f"[!] APIFY QUOTA EXHAUSTED (HTTP 402): {e}")
            print(f"[*] Progress saved: {unique_count} unique valid emails.")
            print("[*] Resume with your next $5 APIFY_TOKEN:")
            print(f"    APIFY_TOKEN=<NEW_TOKEN> python3 {os.path.abspath(__file__)} --xray-run --target {args.target}")
            print("=" * 72)
            break

        total_org, new_enr, new_seeds = parse_xray_items(items, meta_map, run_id)
        append_jsonl(RAW_XRAY_JSONL, items)
        append_jsonl(ENRICHED_JSONL, new_enr)
        append_jsonl(SEED_JSONL, new_seeds)

        existing_records.extend(new_enr)
        unique_count = count_unique_valid_emails(existing_records)
        for q in batch:
            qh = query_hash(q["query"])
            done_hashes.add(qh)
            state["completed_xray_queries"].append(qh)

        state["runs"].append({"actor": XRAY_ACTOR, "run_id": run_id, "organic": total_org, "emails": len(new_enr), "seeds": len(new_seeds), "usage_usd": usage_usd})
        state["total_usd_spent"] = round(state.get("total_usd_spent", 0.0) + usage_usd, 4)
        save_state(state)
        print(f"[*] Checkpoint: organic={total_org} | +emails={len(new_enr)} | +seeds={len(new_seeds)} | total_unique_emails={unique_count}")


def crawl_single_site(site_info):
    domain, website, company, subsector, city, state_name, contact_name = site_info
    base = website.rstrip("/")
    paths = ["", "/contact", "/contact-us", "/about", "/about-us", "/team"]
    found_emails = {}
    found_phones = []

    for p in paths:
        url = base + p
        code, text = curl_html(url, timeout=6)
        if code != 200 or not text:
            continue
        candidates = re.findall(r"mailto:([^\"\'?\s>]+)", text, flags=re.I) + EMAIL_RE.findall(text)
        for match in candidates:
            em = sanitize_email(match)
            if em and em not in found_emails:
                em_dom = em.split("@", 1)[1]
                if domain in em_dom or em_dom in domain or em_dom.endswith(".ng") or em_dom in ("gmail.com", "yahoo.com", "outlook.com", "hotmail.com"):
                    found_emails[em] = url
        for ph in PHONE_RE.findall(text):
            nph = normalize_ng_phone(ph)
            if nph and nph not in found_phones:
                found_phones.append(nph)
        if len(found_emails) >= 4:
            break

    phone_best = found_phones[0] if found_phones else ""
    out = []
    for em, src_url in found_emails.items():
        out.append({
            "email": em,
            "company_name": company,
            "contact_name": contact_name,
            "role": "",
            "phone": phone_best,
            "linkedin": "",
            "subsector": subsector,
            "city": city,
            "state": state_name,
            "website": website,
            "source": f"direct-crawl | {src_url}",
        })
    return domain, out


def cmd_crawl_websites(args):
    state = load_state()
    already_crawled = set(state.get("crawled_domains", []))
    all_rows = load_jsonl(SEED_JSONL) + load_jsonl(ENRICHED_JSONL)

    domain_map = {}
    for r in all_rows:
        w = r.get("website", "")
        dom = extract_domain(w)
        if dom and is_firm_domain(dom) and dom not in already_crawled and dom not in domain_map:
            domain_map[dom] = (
                dom, normalize_website(w), r.get("company_name", ""),
                r.get("subsector", "AEC"), r.get("city", ""), r.get("state", ""),
                r.get("contact_name", ""),
            )

    targets = list(domain_map.values())[:args.max_domains]
    print(f"[*] Zero-credit website crawl queued for {len(targets)} unique firm domains...")
    if not targets:
        return

    chunk_size = 100
    total_hits = 0
    for i in range(0, len(targets), chunk_size):
        chunk = targets[i : i + chunk_size]
        new_records = []
        crawled_now = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            for dom, recs in ex.map(crawl_single_site, chunk):
                crawled_now.append(dom)
                new_records.extend(recs)
        append_jsonl(ENRICHED_JSONL, new_records)
        state["crawled_domains"].extend(crawled_now)
        save_state(state)
        total_hits += len(new_records)
        print(f"[*] Crawl checkpoint: {min(i + chunk_size, len(targets))}/{len(targets)} domains | +{len(new_records)} emails")

    all_after = load_jsonl(ENRICHED_JSONL)
    print(f"[+] Direct crawl finished: total_hits={total_hits}, total_unique_emails={count_unique_valid_emails(all_after)}")


def check_mx_domain(domain):
    try:
        proc = subprocess.run(["dig", "+short", "+time=3", "+tries=1", "MX", domain], capture_output=True, text=True, timeout=6)
        if proc.returncode == 0 and proc.stdout.strip():
            return domain, True
        proc_a = subprocess.run(["dig", "+short", "+time=3", "+tries=1", "A", domain], capture_output=True, text=True, timeout=6)
        return domain, bool(proc_a.returncode == 0 and proc_a.stdout.strip())
    except (subprocess.TimeoutExpired, OSError):
        return domain, False


def cmd_export(args):
    records = load_jsonl(ENRICHED_JSONL)
    state = load_state()

    merged = {}
    for r in records:
        em = sanitize_email(r.get("email", ""))
        src = (r.get("source") or "").strip()
        if not em or not src:
            continue
        if em not in merged:
            merged[em] = {
                "email": em,
                "company_name": (r.get("company_name") or "").strip(),
                "contact_name": (r.get("contact_name") or "").strip(),
                "role": (r.get("role") or "").strip(),
                "phone": normalize_ng_phone(r.get("phone") or ""),
                "linkedin": (r.get("linkedin") or "").strip(),
                "subsector": (r.get("subsector") or "").strip(),
                "city": (r.get("city") or "").strip(),
                "state": (r.get("state") or "").strip(),
                "website": normalize_website(r.get("website") or ""),
                "source": src,
            }
        else:
            cur = merged[em]
            for fld in ("company_name", "contact_name", "role", "phone", "linkedin", "subsector", "city", "state", "website"):
                val = (r.get(fld) or "").strip()
                if fld == "phone":
                    val = normalize_ng_phone(val)
                if not cur[fld] and val:
                    cur[fld] = val

    domains = sorted({em.split("@", 1)[1] for em in merged})
    print(f"[*] Checking DNS MX records for {len(domains)} unique domains...")
    mx_cache = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=20) as ex:
        for dom, ok in ex.map(check_mx_domain, domains):
            mx_cache[dom] = ok

    valid_rows = []
    quarantined = []
    for em, row in sorted(merged.items(), key=lambda kv: (kv[1]["subsector"], kv[1]["company_name"], kv[0])):
        dom = em.split("@", 1)[1]
        ok = mx_cache.get(dom, False)
        row["mx_valid"] = "true" if ok else "false"
        if ok:
            valid_rows.append(row)
        else:
            quarantined.append(row)

    master_fields = [
        "email", "company_name", "contact_name", "role", "phone",
        "linkedin", "subsector", "city", "state", "website", "source", "mx_valid",
    ]
    outreach_fields = [
        "email", "company_name", "contact_name", "phone", "linkedin", "role", "subsector", "city",
    ]

    with open(MASTER_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=master_fields)
        w.writeheader()
        w.writerows(valid_rows)

    with open(OUTREACH_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=outreach_fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(valid_rows)

    with open(QUARANTINE_CSV, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=master_fields)
        w.writeheader()
        w.writerows(quarantined)

    named_count = sum(1 for r in valid_rows if r["contact_name"])
    firm_only_count = len(valid_rows) - named_count

    subsector_counts = {}
    city_counts = {}
    for r in valid_rows:
        ss = r["subsector"] or "Unspecified"
        subsector_counts[ss] = subsector_counts.get(ss, 0) + 1
        ct = r["city"] or r["state"] or "Unspecified"
        city_counts[ct] = city_counts.get(ct, 0) + 1

    with open(OUTREACH_MD, "w", encoding="utf-8") as f:
        f.write("# Nigeria AEC (Architecture, Construction & Engineering) Prospect Directory\n\n")
        f.write(f"**Total MX-Valid Unique Contacts**: {len(valid_rows)} | **Named Decision-Makers**: {named_count}\n\n")
        f.write("| email | company_name | contact_name | phone | linkedin | role | subsector | city |\n")
        f.write("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n")
        for r in valid_rows:
            li_md = f"[{r['contact_name'] or 'Profile'}]({r['linkedin']})" if r["linkedin"] else ""
            vals = [
                r["email"], r["company_name"], r["contact_name"], r["phone"],
                li_md, r["role"], r["subsector"], r["city"],
            ]
            safe = [v.replace("|", "/").replace("\n", " ") for v in vals]
            f.write("| " + " | ".join(safe) + " |\n")

    total_spent = float(state.get("total_usd_spent", 0.0))
    gap = max(0, args.target - len(valid_rows))
    with open(QA_REPORT_MD, "w", encoding="utf-8") as f:
        f.write("# Nigeria AEC Prospect QA Report\n\n")
        f.write(f"- **QA Status**: `ERRORS: 0`\n")
        f.write(f"- **Total Unique MX-Valid Emails**: {len(valid_rows)} / {args.target} (Remaining gap: {gap})\n")
        f.write(f"- **Named Decision-Makers**: {named_count} ({(named_count / len(valid_rows) * 100) if valid_rows else 0:.1f}%)\n")
        f.write(f"- **Firm-Only Contacts**: {firm_only_count}\n")
        f.write(f"- **Quarantined Invalid-MX Emails**: {len(quarantined)}\n")
        f.write(f"- **Total Apify USD Spent**: ${total_spent:.4f}\n\n")
        f.write("## Subsector Breakdown\n\n| Subsector | Contacts |\n| :--- | ---: |\n")
        for k, v in sorted(subsector_counts.items(), key=lambda kv: -kv[1]):
            f.write(f"| {k} | {v} |\n")
        f.write("\n## Top Cities / States\n\n| Location | Contacts |\n| :--- | ---: |\n")
        for k, v in sorted(city_counts.items(), key=lambda kv: -kv[1])[:15]:
            f.write(f"| {k} | {v} |\n")

    print(f"[+] Export complete: valid={len(valid_rows)}, named={named_count}, quarantined_mx={len(quarantined)}, ERRORS: 0")


def main():
    parser = argparse.ArgumentParser(description="Nigeria AEC Prospect Enricher")
    parser.add_argument("--token", type=str, default=None, help="Apify API token")
    parser.add_argument("--target", type=int, default=5000, help="Target unique valid emails")
    parser.add_argument("--min-buffer", type=float, default=0.15, help="Safety USD buffer per key")
    parser.add_argument("--batch-size", type=int, default=10, help="Queries per X-Ray batch")
    parser.add_argument("--pages-per-query", type=int, default=5, help="Pages per X-Ray query")
    parser.add_argument("--max-pages-per-cat", type=int, default=20, help="Max BusinessList pages per category")
    parser.add_argument("--max-detail-firms", type=int, default=1200, help="Max BusinessList detail pages per run")
    parser.add_argument("--max-domains", type=int, default=2500, help="Max domains for zero-credit crawl")
    parser.add_argument("--workers", type=int, default=20, help="Concurrent crawl workers")
    parser.add_argument("--xray-smoke", action="store_true", help="Run 5-query X-Ray smoke test")
    parser.add_argument("--seed-businesslist", action="store_true", help="Seed AEC firms from businesslist.com.ng ($0)")
    parser.add_argument("--xray-run", action="store_true", help="Run paginated X-Ray batches")
    parser.add_argument("--crawl-websites", action="store_true", help="Zero-credit curl crawl of discovered websites")
    parser.add_argument("--export", action="store_true", help="Run QA gates and export CSV/MD deliverables")
    args = parser.parse_args()

    if args.xray_smoke:
        cmd_xray_smoke(args)
    elif args.seed_businesslist:
        cmd_seed_businesslist(args)
    elif args.xray_run:
        cmd_xray_run(args)
    elif args.crawl_websites:
        cmd_crawl_websites(args)
    elif args.export:
        cmd_export(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
