[**العربية — Arabic edition**](README.ar.md) · **English edition** · [Explore the complete software directory](https://digitalsolution9.com/portfolio/software-directory/)

<!-- Digital Solution9 | GitHub profile -->
<div align="center">

<img src="assets/ds9-header-motion.svg" width="100%" alt="DS9 Digital Solution9 animated engineering banner with subtle moving blue light" />

<br />

<strong>ENGINEERING PORTFOLIO &nbsp; / &nbsp; SOFTWARE · SYSTEMS · PRODUCT</strong>

<br /><br />

<a href="#featured-projects"><strong>Featured work</strong></a> &nbsp;·&nbsp;
<a href="#portfolio-insights"><strong>Portfolio insights</strong></a> &nbsp;·&nbsp;
<a href="#engineering-workflows"><strong>Engineering workflows</strong></a> &nbsp;·&nbsp;
<a href="#project-directory"><strong>All projects</strong></a> &nbsp;·&nbsp; <a href="#net-engineering-lab"><strong>.NET lab</strong></a> &nbsp;·&nbsp;
<a href="#engineering-notes"><strong>Engineering notes</strong></a>

</div>

---

<table>
<tr>
<td width="21%" align="center" valign="middle">
<img src="assets/DS9-c.png" width="120" alt="DS9 logo"/></td>
<td width="79%" valign="middle">
<h3>Don't just read the code. Make it prove itself.</h3>
<p>Digital Solution 9 brings together 39 public code repositories and two free standalone utilities across business operations, healthcare workflows, commerce, automation and education. The focus is not just what a screen looks like, but what happens when a real workflow meets an invalid request.</p>
<p>Explore the implementations, follow a reproducible example and inspect the engineering evidence. If something helps you build or learn, star the project, download its source or share a reproducible improvement.</p>
</td>
</tr>
</table>

<table>
<tr>
<td width="33%" align="center"><strong>39 + 2</strong><br/><sub>PUBLIC PROJECT REPOS + FREE TOOLS</sub></td>
<td width="34%" align="center"><strong>6</strong><br/><sub>FEATURED SYSTEMS</sub></td>
<td width="33%" align="center"><strong>3</strong><br/><sub>DOCUMENTED ENGINEERING CASES</sub></td>
</tr>
</table>

<sub>Portfolio scope: local demos, MVPs and engineering reviews. No production-deployment, independently audited security or customer-usage claims are implied by these examples.</sub>

## DS9 Free Tools — useful software, free for everyone

<table><tr><td width="50%"><a href="tools/backupcheck"><img src="tools/backupcheck/portfolio-cover.svg" width="100%" alt="BackupCheck workflow diagram"/></a></td><td width="50%"><a href="tools/dataclean"><img src="tools/dataclean/portfolio-cover.svg" width="100%" alt="DataClean workflow diagram"/></a></td></tr></table>

### Try before you install

**Your data. Your device. Your decision.**

Before moving business data into a new CRM, accounting package or e-commerce system, check it for duplicate rows, inconsistent records and missing values. DataClean's standalone browser edition requires no installation or account.

[**Get DataClean for your browser — English**](tools/dataclean/browser-en.html) · [**العربية**](tools/dataclean/browser-ar.html) · [**Test evidence**](https://github.com/shakaleita/Shakaleita/actions/workflows/dataclean-browser.yml)

Download the HTML file from GitHub and open it locally. Try the fictional demo first. No file uploads or third-party service. The browser edition audits UTF-8 CSV up to 10 MiB / 50,000 data records; it does not repair data or evaluate formulas.



**Private by design. Practical by purpose. Free to use.**

| Utility | What it helps you do | Download and evidence |
| --- | --- | --- |
| **BackupCheck 1.3** | Verify backups with SHA-256, identify differences, track progress and export verification reports. | [Source](tools/backupcheck) · [Tests](https://github.com/shakaleita/Shakaleita/actions/workflows/backupcheck.yml) |
| **DataClean 1.0** | Check CSV exports for duplicates, missing values, inconsistent records and formula-like cells before importing. | [Source](tools/dataclean) · [Tests](https://github.com/shakaleita/Shakaleita/actions/workflows/dataclean.yml) |

Each utility offers separate English and Arabic desktop launch modes and documentation. No accounts, subscriptions or cloud uploads. Source packages include Windows launchers and SHA-256 checksums; Python 3.10+ is required. These are focused utilities, not certified enterprise backup or data-governance suites.

[Explore DS9 Free Tools](https://digitalsolution9.com/portfolio/free-tools/) · [Source package builds](https://github.com/shakaleita/Shakaleita/actions/workflows/free-tools-packages.yml) · [العربية](https://digitalsolution9.com/ar/%d8%a3%d9%84%d8%a3%d8%b9%d9%85%d8%a7%d9%84-%d8%a7%d9%84%d8%b3%d8%a7%d8%a8%d9%82%d8%a9/free-tools-ar/)

## Engineering for recoverability

**A backup is useful only if you can verify it.** The 18 .NET local workspaces now export domain-specific recovery copies and independently replay their recorded operations. The 20 older active software projects include an offline SQLite recovery utility for structural integrity checks, foreign-key validation and verified backup copies. Both approaches refuse to overwrite an existing recovery destination.

Try the free [SQLite Recovery Lab source](https://github.com/shakaleita/nexacrm/blob/main/tools/sqlite_recovery.py) on a synthetic database, or explore the standalone [BackupCheck](tools/backupcheck) for ordinary file backups.

These tools do not replace application-level restore drills, encrypted storage or production disaster-recovery procedures. Follow each project's documented safety instructions.

## Start with something that should never go wrong

**Try a booking conflict, an invalid stock transfer or an overpayment. See the system reject it.**

The .NET engineering lab now includes 18 live guided tours. Each executes a synthetic scenario in memory, deliberately attempts an invalid operation, and checks the expected final result. No saved workspace records are opened by the terminal tour.

| Pick a challenge | Start exploring |
| :-- | :-- |
| **Prevent double bookings** | [Clinic management](https://github.com/shakaleita/Clinic-management-system) · [Source ZIP](https://github.com/shakaleita/Clinic-management-system/archive/refs/heads/main.zip) |
| **Protect inventory** | [Inventory management](https://github.com/shakaleita/Inventory-management) · [Source ZIP](https://github.com/shakaleita/Inventory-management/archive/refs/heads/main.zip) |
| **Reject an overpayment** | [Sales management](https://github.com/shakaleita/Sales-management-system) · [Source ZIP](https://github.com/shakaleita/Sales-management-system/archive/refs/heads/main.zip) |
| **Prevent a stale correction** | [School administration](https://github.com/shakaleita/School-administration) · [Source ZIP](https://github.com/shakaleita/School-administration/archive/refs/heads/main.zip) |

Install the .NET 10 SDK, extract or clone one of the repositories, open its directory and run:

```bash
dotnet run --file app/DS9.cs -- --tour
```

Prefer a visual workspace? Launch with `--web` and select **Try the guided engineering tour**. Each project links to its CI results, setup and documented limitations.

[Browse all projects](#project-directory) · [Explore all 18 .NET workspaces](#net-engineering-lab) · [Visit Digital Solution 9](https://digitalsolution9.com/)

## Featured projects

A selection of six working demonstrations spanning collaboration, commerce, scheduling, sales, monitoring and automation.

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/teamforge-saas"><img src="https://raw.githubusercontent.com/shakaleita/teamforge-saas/main/docs/portfolio-cover.svg" width="240" alt="TeamForge project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/teamforge-saas">TeamForge</a></strong><br/>
  Workspace task boards, Kanban flows and activity history.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/Mercato-E-Commerce-Platform"><img src="https://raw.githubusercontent.com/shakaleita/Mercato-E-Commerce-Platform/main/docs/portfolio-cover.svg" width="240" alt="Mercato project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/Mercato-E-Commerce-Platform">Mercato</a></strong><br/>
  Inventory management and transaction-safe checkout.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/ClinicFlow-Medical-Booking-System"><img src="https://raw.githubusercontent.com/shakaleita/ClinicFlow-Medical-Booking-System/main/docs/portfolio-cover.svg" width="240" alt="ClinicFlow project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/ClinicFlow-Medical-Booking-System">ClinicFlow</a></strong><br/>
  Clinic scheduling with availability and rescheduling rules.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/Pipeline-Sales-CRM"><img src="https://raw.githubusercontent.com/shakaleita/Pipeline-Sales-CRM/main/docs/portfolio-cover.svg" width="240" alt="Pipeline project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/Pipeline-Sales-CRM">Pipeline</a></strong><br/>
  Deal stages, sales activity and weighted pipeline forecasts.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/UptimePilot-API-Monitoring"><img src="https://raw.githubusercontent.com/shakaleita/UptimePilot-API-Monitoring/main/docs/portfolio-cover.svg" width="240" alt="UptimePilot project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/UptimePilot-API-Monitoring">UptimePilot</a></strong><br/>
  HTTP checks, uptime history and reliability reporting.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/agenthub-api"><img src="https://raw.githubusercontent.com/shakaleita/agenthub-api/main/docs/portfolio-cover.svg" width="240" alt="AgentHub API project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/agenthub-api">AgentHub API</a></strong><br/>
  Deterministic rules engine with execution audit history.<br/>
  <sub>Python · FastAPI · SQLite</sub>
</td>
</tr>
</table>

## Latest engineering milestone

All 39 public project repositories have received targeted workflow improvements across two development rounds, including the separate disabled legacy integration's offline lab. Explore batch planning, transactional updates, recovery previews, message catch-up and operational reviews. Three local web interfaces now expose reviewed bulk changes. [Workflow upgrades and how to use them](docs/workflow-upgrades.md).

## Portfolio insights

A visual overview of the **39 public code repositories** by project area and primary technology stack. These figures describe the portfolio, not traffic, customer usage or business performance.

<div align="center">
<img src="assets/motion-project-areas-donut.svg" width="100%" alt="Public projects by primary domain: 17 business, 8 healthcare, 7 automation and data, 6 education and attendance, 1 legacy review." />

<br/>

<img src="assets/motion-technology-stacks.svg" width="100%" alt="Primary technology stacks: 18 C# and .NET, 10 React and FastAPI, 4 Node and Express, 4 Python-first, 2 Laravel, 1 legacy integration." />
</div>

<sub>Each of the 39 public projects is counted once per chart; the two free tools are counted separately. Classification is based on the project descriptions. The graphics are static SVGs for clarity and accessibility.</sub>

## Engineering workflows

Three documented systems expressed as animated process diagrams. The movement follows the **normal path through each workflow**; error conditions remain explained in the supporting notes and repositories.

### 01 / Application architecture

<img src="assets/motion-architecture.svg" width="100%" alt="Animated application flow from web interface to HTTP API, domain rules and database persistence." />

### 02 / Transaction integrity — Mercato

<img src="assets/motion-checkout.svg" width="100%" alt="Animated Mercato checkout workflow, from request through stock validation, transaction and order history." />

[Explore checkout and cancellation safeguards](https://github.com/shakaleita/Mercato-E-Commerce-Platform)

### 03 / Conflict-safe scheduling — ClinicFlow

<img src="assets/motion-scheduling.svg" width="100%" alt="Animated ClinicFlow booking and rescheduling workflow, including availability checking." />

[Explore appointment scheduling and event history](https://github.com/shakaleita/ClinicFlow-Medical-Booking-System)

<sub>The diagrams illustrate key flows, not every failure branch or a live hosted service. For source-level evidence and documented limitations, use the linked repositories.</sub>

## Project directory

<sub>The remaining 15 public code repositories are grouped here. Together with the six featured projects, this section covers the original 21 public projects. The eighteen .NET examples appear in the engineering lab below.</sub>

### 01 — Business systems & operations

Software for day-to-day operations, administrative work and business workflows.

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/nexacrm"><img src="https://raw.githubusercontent.com/shakaleita/nexacrm/main/docs/portfolio-cover.svg" width="240" alt="NexaCRM project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/nexacrm">NexaCRM</a></strong><br/>
  Companies, contacts, deals and scheduled follow-ups.<br/>
  <sub>Node.js · Express · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/bizflow-erp"><img src="https://raw.githubusercontent.com/shakaleita/bizflow-erp/main/docs/portfolio-cover.svg" width="240" alt="BizFlow ERP project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/bizflow-erp">BizFlow ERP</a></strong><br/>
  Suppliers, purchase orders, stock receipts and inventory.<br/>
  <sub>Python · Flask · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/supportdesk-saas"><img src="https://raw.githubusercontent.com/shakaleita/supportdesk-saas/main/docs/portfolio-cover.svg" width="240" alt="SupportDesk project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/supportdesk-saas">SupportDesk</a></strong><br/>
  Support tickets, assignment, queues and internal notes.<br/>
  <sub>Node.js · Express · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/laravel-inventory"><img src="https://raw.githubusercontent.com/shakaleita/laravel-inventory/main/docs/portfolio-cover.svg" width="240" alt="Laravel Inventory project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/laravel-inventory">Laravel Inventory</a></strong><br/>
  Stock movements, SKU constraints and reorder alerts.<br/>
  <sub>PHP · Laravel · MySQL</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/recruitflow"><img src="https://raw.githubusercontent.com/shakaleita/recruitflow/main/docs/portfolio-cover.svg" width="240" alt="RecruitFlow project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/recruitflow">RecruitFlow</a></strong><br/>
  Job openings, applicants and hiring-stage workflows.<br/>
  <sub>Node.js · Express · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/invoicepilot"><img src="https://raw.githubusercontent.com/shakaleita/invoicepilot/main/docs/portfolio-cover.svg" width="240" alt="InvoicePilot project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/invoicepilot">InvoicePilot</a></strong><br/>
  Customer invoices, tax calculations and payment states.<br/>
  <sub>Python · FastAPI · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/teamtask"><img src="https://raw.githubusercontent.com/shakaleita/teamtask/main/docs/portfolio-cover.svg" width="240" alt="TeamTask project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/teamtask">TeamTask</a></strong><br/>
  Team task board with assignments and priorities.<br/>
  <sub>Node.js · Express · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/shopadmin"><img src="https://raw.githubusercontent.com/shakaleita/shopadmin/main/docs/portfolio-cover.svg" width="240" alt="ShopAdmin project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/shopadmin">ShopAdmin</a></strong><br/>
  Product catalogue, orders and fulfilment status.<br/>
  <sub>PHP · Laravel · MySQL</sub>
</td>
</tr>
</table>

### 02 — Content, communication & tools

Products built around better access to information and smoother digital experiences.

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/KnowBase-Document-Search"><img src="https://raw.githubusercontent.com/shakaleita/KnowBase-Document-Search/main/docs/portfolio-cover.svg" width="240" alt="KnowBase project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/KnowBase-Document-Search">KnowBase</a></strong><br/>
  Document search, revision snapshots and knowledge retrieval.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/CourseCraft-Learning"><img src="https://raw.githubusercontent.com/shakaleita/CourseCraft-Learning/main/docs/portfolio-cover.svg" width="240" alt="CourseCraft project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/CourseCraft-Learning">CourseCraft</a></strong><br/>
  Courses, learner progress and completion reports.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/PulseChat-Real-Time-Messaging"><img src="https://raw.githubusercontent.com/shakaleita/PulseChat-Real-Time-Messaging/main/docs/portfolio-cover.svg" width="240" alt="PulseChat project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/PulseChat-Real-Time-Messaging">PulseChat</a></strong><br/>
  Room-based messaging and checked WebSocket workflows.<br/>
  <sub>React · FastAPI · WebSockets</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/InsightLab-Business-Analytics"><img src="https://raw.githubusercontent.com/shakaleita/InsightLab-Business-Analytics/main/docs/portfolio-cover.svg" width="240" alt="InsightLab project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/InsightLab-Business-Analytics">InsightLab</a></strong><br/>
  CSV sales analytics, filters and trend reporting.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/PageCraft-Headless-CMS"><img src="https://raw.githubusercontent.com/shakaleita/PageCraft-Headless-CMS/main/docs/portfolio-cover.svg" width="240" alt="PageCraft project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/PageCraft-Headless-CMS">PageCraft</a></strong><br/>
  Versioned content with publishing and revision comparisons.<br/>
  <sub>React · FastAPI · SQLite</sub>
</td>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/helpbot-widget"><img src="https://raw.githubusercontent.com/shakaleita/helpbot-widget/main/docs/portfolio-cover.svg" width="240" alt="HelpBot Widget project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/helpbot-widget">HelpBot Widget</a></strong><br/>
  Embeddable FAQ search and lightweight self-service help.<br/>
  <sub>Python · Flask · JavaScript</sub>
</td>
</tr>
</table>

### 03 — Engineering archive

<table>
<tr>
<td width="50%" valign="top">
  <a href="https://github.com/shakaleita/Beautyfort-API"><img src="https://raw.githubusercontent.com/shakaleita/Beautyfort-API/master/docs/portfolio-cover.svg" width="240" alt="BeautyFort API project workflow diagram"/></a><br/>
  <strong><a href="https://github.com/shakaleita/Beautyfort-API">BeautyFort API</a></strong><br/>
  Legacy WooCommerce/SOAP integration security and migration review.<br/>
  <sub>Legacy integration · Disabled</sub>
</td>
<td width="50%"></td>
</tr>
</table>

<sub><strong>About BeautyFort:</strong> historical integration material includes credited third-party work. The legacy stock integration is disabled pending a security rewrite; this repository is shown as an engineering review, not as an original finished product.</sub>

## .NET engineering lab

**18 runnable local workspaces · C# / .NET 10 · Windows and Linux CI**

The collection has progressed from domain-core examples to independent single-user local applications. Every repository includes a responsive browser workspace, terminal mode, domain-specific operation cards, bounded persistent journals, executable checks and an isolated guided engineering tour. Local browser access uses a temporary per-launch key, loopback/host/origin restrictions and stale-form rejection.

### Try a project

Install the .NET 10 SDK, clone a repository below, then run from its directory:

```bash
dotnet run --file app/DS9.cs -- --web
```

Open the loopback address in the terminal and enter the temporary key. Each README contains a synthetic example workflow and security boundaries. See the repository Actions tab for the result of its exact revision.

**Scope:** local engineering demonstrations, not complete legacy migrations, multi-user services or certified production systems. Journals are plaintext; never enter real patient, student, employee, biometric or payment records. No archived third-party code, binaries or data are included.

| Project | Engineering focus |
| :-- | :-- |
| [College management](https://github.com/shakaleita/College-management-system) | Capacity-safe enrolment |
| [Clinic management](https://github.com/shakaleita/Clinic-management-system) | Appointment conflict prevention |
| [Dental clinic](https://github.com/shakaleita/Dental-clinic-management) | Decimal-safe estimates |
| [Doctor–patient portal](https://github.com/shakaleita/Doctor-patient-portal) | Revocable access grants |
| [Hospital management](https://github.com/shakaleita/Hospital-management-system) | Exclusive bed allocation |
| [Medical management](https://github.com/shakaleita/Medical-management-system) | Idempotent stock movements |
| [Healthcare platform](https://github.com/shakaleita/Healthcare-management-platform) | Controlled task states |
| [Pharmacy POS](https://github.com/shakaleita/Pharmacy-point-of-sale) | Stock-aware checkout |
| [CRM](https://github.com/shakaleita/Customer-relationship-management) | Deal stages and forecasting |
| [Fingerprint attendance](https://github.com/shakaleita/Fingerprint-attendance) | Event deduplication; no biometric capture |
| [Hotel management](https://github.com/shakaleita/Hotel-management-system) | Room booking conflicts and stay pricing |
| [Inventory management](https://github.com/shakaleita/Inventory-management) | Atomic stock transfers and replay protection |
| [Library management](https://github.com/shakaleita/Library-management-system) | Exclusive book loans and overdue tracking |
| [School administration](https://github.com/shakaleita/School-administration) | Attendance corrections and revision history |
| [Online teaching](https://github.com/shakaleita/Online-teaching-system) | Lesson prerequisites and learner progress |
| [Property management](https://github.com/shakaleita/Property-management-system) | Exclusive property holds and expiry |
| [Retail POS](https://github.com/shakaleita/Retail-point-of-sale) | Idempotent checkout and stock integrity |
| [Sales management](https://github.com/shakaleita/Sales-management-system) | Order states and partial payment reconciliation |

[Explore the DS9 .NET portfolio](https://digitalsolution9.com/portfolio/dotnet-engineering/)

## Engineering notes

Beyond the interface, several projects include a reviewer walkthrough, a documented HTTP interface and notes on trade-offs. These links lead to **real files in the public repositories**.

<details>
<summary><strong>AgentHub API — a rules engine with an audit trail</strong></summary>

**Workflow:** Configure keyword rules → evaluate input in order → return a response → inspect execution history.

The engine is deterministic and does **not** use a generative AI model. That keeps results explainable and makes behaviour reproducible in tests.

**Review:** [Five-minute walkthrough](https://github.com/shakaleita/agenthub-api/blob/main/docs/DEMO.md) · [API reference](https://github.com/shakaleita/agenthub-api/blob/main/docs/API.md) · [Engineering decisions](https://github.com/shakaleita/agenthub-api/blob/main/docs/ENGINEERING.md)

</details>

<details>
<summary><strong>BizFlow ERP — inventory changes with a clear audit path</strong></summary>

**Workflow:** Supplier → purchase order → line items → goods receipt → stock update.

Goods receipt and stock increments are transactional in the local MVP. The engineering notes also document the missing supplier access policies and stock valuation methods—important boundaries for a system of this type.

**Review:** [Five-minute walkthrough](https://github.com/shakaleita/bizflow-erp/blob/main/docs/DEMO.md) · [API reference](https://github.com/shakaleita/bizflow-erp/blob/main/docs/API.md) · [Engineering decisions](https://github.com/shakaleita/bizflow-erp/blob/main/docs/ENGINEERING.md)

</details>

<details>
<summary><strong>NexaCRM — a complete contact-to-deal journey</strong></summary>

**Workflow:** Contact → associated company → qualified deal → follow-up → closed stage.

The application includes persisted business records and read-only aggregate insights. Its engineering notes explicitly flag floating-point currency values as a limitation requiring integer minor units or decimal arithmetic in financial-grade software.

**Review:** [Five-minute walkthrough](https://github.com/shakaleita/nexacrm/blob/main/docs/DEMO.md) · [API reference](https://github.com/shakaleita/nexacrm/blob/main/docs/API.md) · [Engineering decisions](https://github.com/shakaleita/nexacrm/blob/main/docs/ENGINEERING.md)

</details>

### Additional technical walkthroughs

| Project | Traceable workflow | Open the walkthrough |
| :-- | :-- | :-- |
| **SupportDesk** | Intake → triage → assignment → notes → resolution | [Review the demo](https://github.com/shakaleita/supportdesk-saas/blob/main/docs/DEMO.md) |
| **InvoicePilot** | Customer → draft invoice → tax → payment state → report | [Review the demo](https://github.com/shakaleita/invoicepilot/blob/main/docs/DEMO.md) |
| **HelpBot Widget** | FAQ administration, search and embedded help | [Review the demo](https://github.com/shakaleita/helpbot-widget/blob/main/docs/DEMO.md) |

<sub>These are locally reproducible portfolio demonstrations. Documentation, automated checks and example workflows are evidence of implementation scope—not independent security, accessibility or production certification.</sub>

## Technology

<table>
<tr><td><strong>Interfaces</strong></td><td>React · Vite · JavaScript · HTML · CSS</td></tr>
<tr><td><strong>Services &amp; APIs</strong></td><td>Python · FastAPI · Flask · Node.js · Express · PHP · Laravel · C# · .NET</td></tr>
<tr><td><strong>Persistence</strong></td><td>SQLite · MySQL · validation and transaction handling</td></tr>
<tr><td><strong>Quality &amp; tooling</strong></td><td>pytest · integration testing · Docker · GitHub Actions</td></tr>
</table>

### Engineering priorities

**Clarity:** understandable code, accessible interfaces and explicit workflows.

**Correctness:** validation, predictable state transitions and tests against important behaviour.

**Practicality:** focused scope, reproducible local demos and documented limitations.

**Iteration:** prototypes evolve through review, better modelling and targeted improvements.

---

<div align="center">

<a href="https://github.com/shakaleita?tab=repositories"><strong>Browse all public repositories</strong></a> &nbsp;·&nbsp; <a href="docs/ENGINEERING-ATLAS.md"><strong>Engineering field guide</strong></a> &nbsp;·&nbsp; <a href="#featured-projects">Back to featured projects</a>

<br/><br/>

<img src="assets/ds9-footer.svg" width="100%" alt="Digital Solution9 · Built with care, designed for real workflows" />

<br/>

<sub>Digital Solution9 · Software / Systems / Product</sub>

<br/><br/>

<img src="assets/primeecho-logo.png" width="40" alt="PrimeEcho logo" />

</div>
