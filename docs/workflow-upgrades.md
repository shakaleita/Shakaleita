# DS9 engineering upgrade — practical workflows

[العربية](workflow-upgrades.ar.md) · [Public portfolio](https://github.com/shakaleita)

This is a development milestone, not a production certification. Use local synthetic data, preserve backups, and follow the individual project’s authentication and setup instructions.

## 18 .NET workspaces

Create a UTF-8 JSON array of 1–100 mutating command strings from the project's guided examples. Stop the active session and run:

```powershell
dotnet run --file app/DS9.cs -- --plan batch.json
dotnet run --file app/DS9.cs -- --apply batch.json PLAN_SHA256
```

Replace PLAN_SHA256 with the actual preview digest. A changed journal or invalid operation rejects the whole batch. Preview can create a local directory and lock file, but adds no business operations. The digest is not a signature. Single-user plaintext demo only.

## Application workflow additions

| Project | Entry point | Capability |
| --- | --- | --- |
| [SupportDesk](https://github.com/shakaleita/supportdesk-saas) | `POST /api/tickets/batch-status` | Bulk ticket state changes; existing agent assignments are preserved. |
| [TeamTask](https://github.com/shakaleita/teamtask) | `POST /api/tasks/batch-status` | Bulk task state changes with rollback and history. |
| [RecruitFlow](https://github.com/shakaleita/recruitflow) | `POST /api/candidates/batch-stage` | Operator-selected recruitment stage updates; no automated hiring decisions. |
| [BizFlow ERP](https://github.com/shakaleita/bizflow-erp) | `POST /api/purchase-orders/batch-receive` | Receive 1–50 purchase orders together; no duplicate receipt. |
| [AgentHub](https://github.com/shakaleita/agenthub-api) | `POST /api/agents/{id}/evaluate` | Evaluate up to 50 expected-output cases without writing execution history. |
| [InvoicePilot](https://github.com/shakaleita/invoicepilot) | `POST /api/invoices/batch-status` | Bulk status updates; finalised invoices remain protected. |
| [KnowBase](https://github.com/shakaleita/KnowBase-Document-Search) | `GET /api/documents/{id}/restore-preview/{revision_id}` | Preview changes and bind restore to current content digest. |
| [PulseChat](https://github.com/shakaleita/PulseChat-Real-Time-Messaging) | `GET /api/rooms/{room}/catch-up` | Retrieve missed messages using an ID cursor and room scope. |
| [PageCraft](https://github.com/shakaleita/PageCraft-Headless-CMS) | `POST /api/pages/batch-publish` | Review version and status before publishing several pages. |
| [UptimePilot](https://github.com/shakaleita/UptimePilot-API-Monitoring) | `GET /api/monitors/{id}/incidents` | Group observed failed checks into incident sequences, not continuous uptime. |
| [TeamForge](https://github.com/shakaleita/teamforge-saas) | `GET /api/workspace-review?workspace=NAME` | Outstanding, unassigned and overdue tasks plus prioritised focus list. |
| [HelpBot](https://github.com/shakaleita/helpbot-widget) | `GET /api/faqs/{id}/review; PUT /api/faqs/{id}` | Review digest prevents stale edits from overwriting content. |
| [Laravel Inventory](https://github.com/shakaleita/laravel-inventory) | `POST /api/products/batch-adjust` | Stock adjustments with expected quantities and ledger entries. |
| [ShopAdmin](https://github.com/shakaleita/shopadmin) | `POST /api/orders/batch-status` | Bulk order transitions respecting allowed fulfilment states. |
| [Legacy SOAP lab](https://github.com/shakaleita/Beautyfort-API) | `python lab/mock_inventory.py compare reference.xml incoming.xml` | Compare fictional local snapshots only; historical plugin disabled. |

## Example requests

For SupportDesk, TeamTask and RecruitFlow, send JSON such as `{"changes":[{"id":1,"expected":"open","next":"resolved"}]}` to the appropriate endpoint, substituting states from that project. NexaCRM uses `expected_stage` and `stage`. The new review-and-commit panels in NexaCRM, SupportDesk and TeamTask expose these operations in the existing local browser interface. Review is local; the server validates and commits the requested batch atomically.

BizFlow uses `{"order_ids":[1,2]}`. InvoicePilot and ShopAdmin use expected and next states (ShopAdmin's target field is `status`). Laravel Inventory uses `id`, `expected_quantity`, `change` and `reason` per change. For FastAPI projects, use the local OpenAPI documentation where available to inspect the schemas and authentication requirements.

Earlier milestone additions: [NexaCRM](https://github.com/shakaleita/nexacrm) batch deal updates; [Mercato](https://github.com/shakaleita/Mercato-E-Commerce-Platform) cart checkout; [InsightLab](https://github.com/shakaleita/InsightLab-Business-Analytics) CSV preview; [Pipeline](https://github.com/shakaleita/Pipeline-Sales-CRM) bulk deal stages; [CourseCraft](https://github.com/shakaleita/CourseCraft-Learning) cohort progress; [ClinicFlow](https://github.com/shakaleita/ClinicFlow-Medical-Booking-System) batch rescheduling.

Check each repository’s Actions tab for the current commit’s results. API tests and static analysis do not replace visual, security, or production acceptance.