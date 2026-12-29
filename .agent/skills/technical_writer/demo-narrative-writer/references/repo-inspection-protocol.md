# Target Project Repository Inspection Protocol

Before drafting **Part 3 (Product Demos)** or **Part 4 (Tutorials)**, the technical writer must browse the actual project repository so every route, navigation label, button, tab, form field, validation rule, and confirmation message matches real production code.

---

## 1. Canonical Project Repository Roots

Select the repository matching the active **Brand** and **User-Provided Demo Focus** (in strict isolation from `Sprint-*` folders per `ISO-01`):

| Brand | Canonical Repository Path | Expected Architecture Notes |
| :--- | :--- | :--- |
| **Ofia.ng** | `/Volumes/ReedBreedCC/ofia_ng` | Commerce ERP, AEC Practice Manager, Shopfront, Inventory IMS, Marketplace/Escrow, SmartPOS |
| **ComplianceHub.ng** | `/Volumes/ReedBreedCC/compliancehub_ng` | CAC Governance, HubCalendar, HubAML, HubPrivacy |
| **ResultsPro.ng** | `/Volumes/ReedBreedCC/resultspro-suite` | Multi-app suite/monorepo (SchoolHub, ClassroomPro, CoursesPro, ExamsPro, TutorsPro, Institutional Compliance Matrix) — inspect top-level `apps/`, `packages/`, or sub-app folders first |

---

## 2. Read-Only Codebase Inspection Workflow (6 Steps)

0. **Anchor Exploration to the User's Demo Focus**:
   - Extract the focus keywords, target workflows, and user roles from the **User-Provided Demo Focus**.
   - Browse the repository's top-level directory and module layout to understand how the project organizes those capabilities before zooming into individual routes or components.
1. **Map Top-Level Structure & Stack**:
   - Inspect root files (`package.json`, `composer.json`, `pyproject.toml`, `apps/`, `src/`, `app/`, `pages/`, `routes/`) to identify the framework (Next.js App/Pages Router, React/Vite, Laravel, Django, Vue, etc.).
   - For `/Volumes/ReedBreedCC/resultspro-suite`, first identify which sub-application owns the sprint's target module before mapping routes.
2. **Extract Routes & Page Entrypoints**:
   - Locate route definitions (`app/**/page.tsx`, `pages/**/*.tsx`, `routes/web.php`, `urls.py`, router config files).
   - Record the exact URL path (e.g., `/erp/admin/pos`, `/modules/hubaml`) and its source file.
3. **Extract Navigation Labels & Hierarchy**:
   - Inspect sidebar, topbar, and breadcrumb components to capture the **exact human-readable menu labels** (e.g., `Inventory > Warehouses`, not guessed names).
4. **Inspect Target Page Components & Interactive Flows**:
   - Read the page component and its child modals/drawers/tables to verify:
     - Tab names, filter dropdowns, and search inputs
     - Primary/secondary button labels (e.g., `Reconcile Shift`, `Generate ePOD`, `Export CSV`)
     - Form fields, required validations, and empty states
     - Success toast / confirmation banner text
5. **Inspect Permissions & Edge Cases for Part 4 Tutorials**:
   - Check role/permission guards (RBAC middleware, `can(...)`, `useAuth`, role checks) and error/validation handlers so Part 4 *"How-to"* questions reflect real constraints users encounter.

---

## 3. Sandbox & Unbuilt Feature Guardrails

* **Workspace Access Check**: If the target sibling repository (`/Volumes/ReedBreedCC/ofia_ng`, `/Volumes/ReedBreedCC/compliancehub_ng`, or `/Volumes/ReedBreedCC/resultspro-suite`) is outside the current sandbox and returns `Operation not permitted` or cannot be read, **stop and inform the user** so they can add the directory to the workspace or grant read access. Never fabricate routes or UI labels to work around an unreadable directory.
* **Unbuilt / Planned Features**: If a campaign brief mentions a feature that does not yet exist in the inspected repository, mark it explicitly as `[REPO-UNVERIFIED — CONFIRM BEFORE CAPTURE]` in the Repo Feature Inventory and QA report, and confirm with the product owner before scheduling screen capture.
