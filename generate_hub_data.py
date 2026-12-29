#!/usr/bin/env python3
"""
ResultsPro & Ofia 9MM Content Hub - Live Directory Scanner & Cache Generator
Scans all 400 deliverables across Sprint-01 to Sprint-08 (Weeks 01 to 10)
and produces:
  1. content-data.json (for HTTP/static hosting)
  2. content-data.js   (window.CONTENT_HUB_FILES = [...], enables file:/// browsing with zero CORS issues)
  3. Optionally synchronizes the embedded INITIAL_FALLBACK_FILES in contenthub.html & index.html
"""

import os
import sys
import re
import json
import glob
import html
import time

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

def extract_title(content, filename, is_html):
    if is_html:
        m = re.search(r'<title>(.*?)</title>', content, re.IGNORECASE | re.DOTALL)
        if m:
            return html.unescape(m.group(1).strip())
    else:
        m = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if m:
            title = m.group(1).strip()
            # Strip emojis
            title = re.sub(r'[\U00010000-\U0010ffff\u2600-\u27bf\s]+', ' ', title).strip()
            # Strip deliverable prefixes
            title = re.sub(r'^(?:Video Script:\s*|Email Blast:\s*|Social Media & Carousel Pack:\s*|Social Media Distribution Pack:\s*)', '', title, flags=re.IGNORECASE).strip()
            return title.strip('"\'')
    return os.path.splitext(filename)[0]

def detect_stream(filename):
    fn = filename.lower()
    if fn == 'blog-post.md':
        return {'stream': 'blog', 'streamLabel': 'Stream 1: Blog & SEO Guide', 'streamOrder': 1}
    elif fn == 'email-blast.html':
        return {'stream': 'email', 'streamLabel': 'Stream 2: HTML Email Newsletter', 'streamOrder': 2}
    elif fn == 'email-blast.md':
        return {'stream': 'email-md', 'streamLabel': 'Stream 2: Email Strategy & Subject Lines', 'streamOrder': 3}
    elif fn == 'video-script.md':
        return {'stream': 'video', 'streamLabel': 'Stream 3: Dual-Track Video Script', 'streamOrder': 4}
    elif fn == 'social-media-carousel.md':
        return {'stream': 'carousel', 'streamLabel': 'Stream 4: Social Media / Carousel Pack', 'streamOrder': 5}
    elif fn == 'demo-script.md' or 'demo-script' in fn:
        return {'stream': 'demo-script', 'streamLabel': 'Stream 5: Product Demo Script (16:9)', 'streamOrder': 6}
    return {'stream': 'general', 'streamLabel': 'General Deliverable', 'streamOrder': 7}

def normalize_week(week_folder):
    m = re.search(r'week[-_ ]?(\d+)', week_folder, re.IGNORECASE)
    if m:
        return f"Week {int(m.group(1)):02d}"
    m_mod = re.search(r'module[-_ ]?(\d+)', week_folder, re.IGNORECASE)
    if m_mod:
        return f"Module {int(m_mod.group(1)):02d}"
    m_mon = re.search(r'month[-_ ]?(\d+)', week_folder, re.IGNORECASE)
    if m_mon:
        return f"Month {int(m_mon.group(1)):02d}"
    return week_folder

def extract_demo_metadata(content, rel_path):
    """Extract sprint, brand, module/month label, targetRepo, and courseTitle from a demo-script."""
    combined = f"{rel_path}\n{content[:3000]}"
    brand = 'ofia'
    if re.search(r'compliancehub_ng|compliancehub', combined, re.IGNORECASE):
        brand = 'compliancehub'
    elif re.search(r'resultspro-suite|resultspro', combined, re.IGNORECASE):
        brand = 'resultspro'
    elif re.search(r'ofia_ng|ofia', combined, re.IGNORECASE):
        brand = 'ofia'

    sprint_key = f"demo-{brand}"

    mod_match = re.search(r'\|\s*\*\*Module Number\*\*\s*\|\s*Module\s*0?(\d+)', content, re.IGNORECASE)
    if mod_match:
        week_label = f"Module {int(mod_match.group(1)):02d}"
    else:
        mon_match = re.search(r'(?:Month|Campaign)[-_ ]?0?(\d+)', combined, re.IGNORECASE)
        if mon_match:
            week_label = f"Month {int(mon_match.group(1)):02d}"
        else:
            parts = rel_path.replace('\\', '/').split('/')
            week_label = parts[-2] if len(parts) >= 2 else 'Product Demo'

    repo_match = re.search(r'(/Volumes/ReedBreedCC/(?:ofia_ng|compliancehub_ng|resultspro-suite))', content)
    target_repo = repo_match.group(1) if repo_match else ''

    course_match = re.search(r'\|\s*\*\*Course Title\*\*\s*\|\s*([^|\n]+)\|', content, re.IGNORECASE)
    course_title = course_match.group(1).strip() if course_match else ''

    return {
        'brand': brand,
        'sprint': sprint_key,
        'week': week_label,
        'targetRepo': target_repo,
        'courseTitle': course_title,
    }

def main():
    print(f"Scanning 9MM repository at: {ROOT_DIR}")
    results = []
    
    # Locate all Sprint-* folders
    sprint_pattern = os.path.join(ROOT_DIR, "[Ss]print-*")
    sprint_dirs = sorted([d for d in glob.glob(sprint_pattern) if os.path.isdir(d)])
    
    if not sprint_dirs:
        # Fallback to direct listing
        sprint_dirs = sorted([
            os.path.join(ROOT_DIR, d) for d in os.listdir(ROOT_DIR)
            if os.path.isdir(os.path.join(ROOT_DIR, d)) and 'sprint' in d.lower()
        ])

    print(f"Found {len(sprint_dirs)} Sprint directories.")

    for s_dir in sprint_dirs:
        sprint_name = os.path.basename(s_dir)
        sprint_key = sprint_name.lower()
        
        for root, dirs, files in os.walk(s_dir):
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext not in ('.md', '.html', '.htm'):
                    continue
                
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, ROOT_DIR)
                rel_dir = os.path.dirname(rel_path)
                dir_parts = rel_dir.replace('\\', '/').split('/')
                
                sprint_folder = dir_parts[0] if len(dir_parts) > 0 else sprint_name
                week_folder = '/'.join(dir_parts[1:]) if len(dir_parts) > 1 else 'General'
                
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                except Exception as e:
                    print(f"Error reading {full_path}: {e}")
                    continue
                
                is_html = ext in ('.html', '.htm')
                stream_info = detect_stream(file)
                title = extract_title(content, file, is_html)
                week_normalized = normalize_week(week_folder)
                demo_meta = extract_demo_metadata(content, rel_path) if stream_info['stream'] == 'demo-script' else {}
                
                # Slug ID
                clean_id = re.sub(r'[^a-zA-Z0-9]+', '-', f"{sprint_folder}-{week_folder}-{file}").lower().strip('-')
                
                # Metrics
                char_count = len(content)
                # Simple word count stripping HTML tags if HTML
                plain_text = re.sub(r'<[^>]+>', ' ', content) if is_html else content
                words = re.findall(r'\b\w+\b', plain_text)
                word_count = len(words)
                
                stat = os.stat(full_path)
                
                entry = {
                    'id': clean_id,
                    'path': rel_path.replace('\\', '/'),
                    'fileName': file,
                    'filename': file,
                    'cleanLabel': file,
                    'sprint': sprint_key,
                    'sprintFolder': sprint_folder,
                    'cluster': sprint_folder,
                    'clusterFolder': sprint_folder,
                    'week': week_normalized,
                    'weekRaw': week_folder,
                    'weekFolder': week_folder,
                    'stream': stream_info['stream'],
                    'streamLabel': stream_info['streamLabel'],
                    'streamOrder': stream_info['streamOrder'],
                    'isHtml': is_html,
                    'title': title,
                    'size': stat.st_size,
                    'charCount': char_count,
                    'wordCount': word_count,
                    'lastModified': int(stat.st_mtime),
                    'content': content
                }
                if demo_meta.get('targetRepo'):
                    entry['targetRepo'] = demo_meta['targetRepo']
                if demo_meta.get('courseTitle'):
                    entry['courseTitle'] = demo_meta['courseTitle']
                results.append(entry)

    # Scan Campaign-Demos/ for standalone monthly product demo scripts
    campaign_demos_dir = os.path.join(ROOT_DIR, 'Campaign-Demos')
    if os.path.isdir(campaign_demos_dir):
        for root, dirs, files in os.walk(campaign_demos_dir):
            dirs[:] = sorted([d for d in dirs if not d.startswith('.')])
            for file in sorted(files):
                if file.startswith('.') or file.lower() == 'readme.md':
                    continue
                if os.path.splitext(file)[1].lower() != '.md':
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, ROOT_DIR).replace('\\', '/')
                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                except Exception as e:
                    print(f"Error reading {full_path}: {e}")
                    continue
                stream_info = detect_stream(file)
                if stream_info['stream'] == 'general':
                    stream_info = {'stream': 'demo-script', 'streamLabel': 'Stream 5: Product Demo Script (16:9)', 'streamOrder': 6}
                demo_meta = extract_demo_metadata(content, rel_path)
                title = extract_title(content, file, False)
                clean_id = re.sub(r'[^a-zA-Z0-9]+', '-', rel_path).lower().strip('-')
                word_count = len(re.findall(r'\b\w+\b', content))
                stat = os.stat(full_path)
                entry = {
                    'id': clean_id,
                    'path': rel_path,
                    'fileName': file,
                    'filename': file,
                    'cleanLabel': file,
                    'sprint': demo_meta['sprint'],
                    'sprintFolder': demo_meta['sprint'],
                    'cluster': demo_meta['sprint'],
                    'clusterFolder': demo_meta['sprint'],
                    'brand': demo_meta['brand'],
                    'week': demo_meta['week'],
                    'weekRaw': os.path.basename(os.path.dirname(full_path)),
                    'weekFolder': os.path.basename(os.path.dirname(full_path)),
                    'stream': stream_info['stream'],
                    'streamLabel': stream_info['streamLabel'],
                    'streamOrder': stream_info['streamOrder'],
                    'isHtml': False,
                    'title': title,
                    'size': stat.st_size,
                    'charCount': len(content),
                    'wordCount': word_count,
                    'lastModified': int(stat.st_mtime),
                    'content': content,
                }
                if demo_meta['targetRepo']:
                    entry['targetRepo'] = demo_meta['targetRepo']
                if demo_meta['courseTitle']:
                    entry['courseTitle'] = demo_meta['courseTitle']
                results.append(entry)

    # Sort results consistently
    results.sort(key=lambda x: (x['sprint'], x['week'], x.get('streamOrder', 99)))

    print(f"Total deliverables scanned: {len(results)}")

    # 1. Output content-data.json
    json_path = os.path.join(ROOT_DIR, 'content-data.json')
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False)
    print(f"✓ Wrote {json_path} ({os.path.getsize(json_path):,} bytes)")

    # 2. Output content-data.js
    js_path = os.path.join(ROOT_DIR, 'content-data.js')
    json_str = json.dumps(results, ensure_ascii=False)
    with open(js_path, 'w', encoding='utf-8') as f:
        f.write("window.CONTENT_HUB_FILES = " + json_str + ";\n")
    print(f"✓ Wrote {js_path} ({os.path.getsize(js_path):,} bytes)")

    # 3. Synchronize HTML files if needed (clean syntax-safe replacement)
    for html_file in ['contenthub.html', 'index.html']:
        target_path = os.path.join(ROOT_DIR, html_file)
        if os.path.exists(target_path):
            try:
                with open(target_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if file has corrupted multi-line fallback and clean it
                start_marker = "<script>\nconst INITIAL_FALLBACK_FILES ="
                end_marker = "const SPRINT_METADATA = {"
                
                s_idx = content.find("<script>\nconst INITIAL_FALLBACK_FILES =")
                if s_idx == -1:
                    s_idx = content.find("<script>\r\nconst INITIAL_FALLBACK_FILES =")
                e_idx = content.find(end_marker)
                
                if s_idx != -1 and e_idx != -1 and e_idx > s_idx:
                    clean_header = "<script>\nconst INITIAL_FALLBACK_FILES = (typeof window !== 'undefined' && window.CONTENT_HUB_FILES) ? window.CONTENT_HUB_FILES : [];\n\n"
                    cleaned = content[:s_idx] + clean_header + content[e_idx:]
                    cache_bust = int(time.time())
                    cleaned = re.sub(
                        r'<script src="content-data\.js(?:\?v=[^"]*)?"></script>',
                        f'<script src="content-data.js?v={cache_bust}"></script>',
                        cleaned
                    )
                    def _week_sort_key(w):
                        wl = str(w).lower()
                        rank = 0 if wl.startswith('week') else (1 if wl.startswith('module') else (2 if wl.startswith('month') else 3))
                        m_num = re.search(r'\d+', str(w))
                        num = int(m_num.group(0)) if m_num else 999
                        return (rank, num, str(w))
                    unique_weeks = sorted({x['week'] for x in results if x.get('week')}, key=_week_sort_key)
                    week_pills_lines = [
                        '        <div class="filter-cluster-group" id="week-filter-pills">',
                        '          <span style="font-weight:700; color:var(--text-heading); margin-right:4px; font-size:0.8rem; align-self:center;">Week:</span>',
                        '          <button class="filter-btn active" data-week="all" onclick="setWeekFilter(\'all\')">All Weeks</button>'
                    ]
                    for w_lbl in unique_weeks:
                        week_pills_lines.append(f'          <button class="filter-btn" data-week="{w_lbl}" onclick="setWeekFilter(\'{w_lbl}\')">{w_lbl}</button>')
                    week_pills_lines.append('        </div>')
                    cleaned = re.sub(
                        r'^[ \t]*<div class="filter-cluster-group" id="week-filter-pills">[\s\S]*?^[ \t]*</div>',
                        '\n'.join(week_pills_lines),
                        cleaned,
                        count=1,
                        flags=re.MULTILINE
                    )
                    cleaned = re.sub(
                        r'(<span id="hubResultsCount"[^>]*>)Showing \d+ assets(</span>)',
                        rf'\g<1>Showing {len(results)} assets\g<2>',
                        cleaned
                    )
                    with open(target_path, 'w', encoding='utf-8') as f:
                        f.write(cleaned)
                    print(f"✓ Cleaned and verified {html_file} (cache-buster v={cache_bust})")
            except Exception as e:
                print(f"⚠️ Could not verify {html_file}: {e}")

    print(f"\n✅ Sync Complete! All {len(results)} deliverables are fully refreshed in content-data.js.")
    print("👉 Open contenthub.html or index.html directly in your web browser.")

if __name__ == '__main__':
    main()
