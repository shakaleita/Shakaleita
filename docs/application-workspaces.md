# DS9 application usability milestone

[العربية](application-workspaces.ar.md) · [Previous workflow milestone](workflow-upgrades.md)

## Use the features, not just the API

- **18 .NET workspaces:** run `dotnet run --file app/DS9.cs -- --web`, unlock with the terminal's temporary access key, paste the JSON command array in Batch operations, preview and commit. The browser accepts up to 6,000 characters and 100 operations; stale forms and changed state are rejected. The isolated tour supplies sample operations. Use synthetic data only.
- **AgentHub, BizFlow, HelpBot, InvoicePilot and RecruitFlow:** open the local dashboard and find the new review or assurance workspace. Inspect results before committing; the AgentHub evaluation does not record execution history.
- **React applications:** new panels for reviewed checkout, CSV import, revision recovery, bulk publication, schedule changes, cohort progress, pipeline updates, chat recovery, incident history and workload review. Use the existing owner authentication. The checkout has no live payment, and incident timelines are observations, not continuous uptime measurements.
- **Laravel Inventory and ShopAdmin:** review up to 50 stock adjustments or fulfilment changes, then commit with the existing CSRF-protected local session.

NexaCRM, SupportDesk and TeamTask already received their browser batch panels in the previous milestone. The historical BeautyFort integration remains disabled; its synthetic offline CLI lab is separate. BackupCheck and DataClean are not part of this application-interface change.

## Verification evidence

The following runs were observed passing for the listed feature commits. These are not a live status dashboard or production certification. .NET HTTP self-tests exercise the local server, not graphical browser interaction. React build and API workflows do not establish complete visual or end-to-end acceptance. Some subsequent commits may have different run status.

| Project | Evidence |
| --- | --- |
| [Inventory-management](https://github.com/shakaleita/Inventory-management) | [Passed configured checks](https://github.com/shakaleita/Inventory-management/actions/runs/53206757950) |
| [College-management-system](https://github.com/shakaleita/College-management-system) | [Passed configured checks](https://github.com/shakaleita/College-management-system/actions/runs/53206995385) |
| [Clinic-management-system](https://github.com/shakaleita/Clinic-management-system) | [Passed configured checks](https://github.com/shakaleita/Clinic-management-system/actions/runs/53207008440) |
| [Dental-clinic-management](https://github.com/shakaleita/Dental-clinic-management) | [Passed configured checks](https://github.com/shakaleita/Dental-clinic-management/actions/runs/53207002668) |
| [Doctor-patient-portal](https://github.com/shakaleita/Doctor-patient-portal) | [Passed configured checks](https://github.com/shakaleita/Doctor-patient-portal/actions/runs/53207020241) |
| [Hospital-management-system](https://github.com/shakaleita/Hospital-management-system) | [Passed configured checks](https://github.com/shakaleita/Hospital-management-system/actions/runs/53207023963) |
| [Medical-management-system](https://github.com/shakaleita/Medical-management-system) | [Passed configured checks](https://github.com/shakaleita/Medical-management-system/actions/runs/53207013967) |
| [Healthcare-management-platform](https://github.com/shakaleita/Healthcare-management-platform) | [Passed configured checks](https://github.com/shakaleita/Healthcare-management-platform/actions/runs/53207055601) |
| [Pharmacy-point-of-sale](https://github.com/shakaleita/Pharmacy-point-of-sale) | [Passed configured checks](https://github.com/shakaleita/Pharmacy-point-of-sale/actions/runs/53207061608) |
| [Customer-relationship-management](https://github.com/shakaleita/Customer-relationship-management) | [Passed configured checks](https://github.com/shakaleita/Customer-relationship-management/actions/runs/53207067181) |
| [Fingerprint-attendance](https://github.com/shakaleita/Fingerprint-attendance) | [Passed configured checks](https://github.com/shakaleita/Fingerprint-attendance/actions/runs/53207072298) |
| [Hotel-management-system](https://github.com/shakaleita/Hotel-management-system) | [Passed configured checks](https://github.com/shakaleita/Hotel-management-system/actions/runs/53207078310) |
| [Library-management-system](https://github.com/shakaleita/Library-management-system) | [Passed configured checks](https://github.com/shakaleita/Library-management-system/actions/runs/53207083334) |
| [School-administration](https://github.com/shakaleita/School-administration) | [Passed configured checks](https://github.com/shakaleita/School-administration/actions/runs/53207116924) |
| [Online-teaching-system](https://github.com/shakaleita/Online-teaching-system) | [Passed configured checks](https://github.com/shakaleita/Online-teaching-system/actions/runs/53207123479) |
| [Property-management-system](https://github.com/shakaleita/Property-management-system) | [Passed configured checks](https://github.com/shakaleita/Property-management-system/actions/runs/53207128716) |
| [Retail-point-of-sale](https://github.com/shakaleita/Retail-point-of-sale) | [Passed configured checks](https://github.com/shakaleita/Retail-point-of-sale/actions/runs/53207132975) |
| [Sales-management-system](https://github.com/shakaleita/Sales-management-system) | [Passed configured checks](https://github.com/shakaleita/Sales-management-system/actions/runs/53207138073) |
| [agenthub-api](https://github.com/shakaleita/agenthub-api) | [Passed configured checks](https://github.com/shakaleita/agenthub-api/actions/runs/53206939320) |
| [bizflow-erp](https://github.com/shakaleita/bizflow-erp) | [Passed configured checks](https://github.com/shakaleita/bizflow-erp/actions/runs/53206934556) |
| [helpbot-widget](https://github.com/shakaleita/helpbot-widget) | [Passed configured checks](https://github.com/shakaleita/helpbot-widget/actions/runs/53206943576) |
| [invoicepilot](https://github.com/shakaleita/invoicepilot) | [Passed configured checks](https://github.com/shakaleita/invoicepilot/actions/runs/53207200259) |
| [recruitflow](https://github.com/shakaleita/recruitflow) | [Passed configured checks](https://github.com/shakaleita/recruitflow/actions/runs/53207207123) |
| [Pipeline-Sales-CRM](https://github.com/shakaleita/Pipeline-Sales-CRM) | [Passed configured checks](https://github.com/shakaleita/Pipeline-Sales-CRM/actions/runs/53207506757) |
| [PageCraft-Headless-CMS](https://github.com/shakaleita/PageCraft-Headless-CMS) | [Passed configured checks](https://github.com/shakaleita/PageCraft-Headless-CMS/actions/runs/53207497903) |
| [ClinicFlow-Medical-Booking-System](https://github.com/shakaleita/ClinicFlow-Medical-Booking-System) | [Passed configured checks](https://github.com/shakaleita/ClinicFlow-Medical-Booking-System/actions/runs/53207502121) |
| [CourseCraft-Learning](https://github.com/shakaleita/CourseCraft-Learning) | [Passed configured checks](https://github.com/shakaleita/CourseCraft-Learning/actions/runs/53207511634) |
| [Mercato-E-Commerce-Platform](https://github.com/shakaleita/Mercato-E-Commerce-Platform) | [Passed configured checks](https://github.com/shakaleita/Mercato-E-Commerce-Platform/actions/runs/53208003586) |
| [InsightLab-Business-Analytics](https://github.com/shakaleita/InsightLab-Business-Analytics) | [Passed configured checks](https://github.com/shakaleita/InsightLab-Business-Analytics/actions/runs/53207689062) |
| [KnowBase-Document-Search](https://github.com/shakaleita/KnowBase-Document-Search) | [Passed configured checks](https://github.com/shakaleita/KnowBase-Document-Search/actions/runs/53207619426) |
| [PulseChat-Real-Time-Messaging](https://github.com/shakaleita/PulseChat-Real-Time-Messaging) | [Passed configured checks](https://github.com/shakaleita/PulseChat-Real-Time-Messaging/actions/runs/53207753868) |
| [UptimePilot-API-Monitoring](https://github.com/shakaleita/UptimePilot-API-Monitoring) | [Passed configured checks](https://github.com/shakaleita/UptimePilot-API-Monitoring/actions/runs/53207758168) |
| [teamforge-saas](https://github.com/shakaleita/teamforge-saas) | [Passed configured checks](https://github.com/shakaleita/teamforge-saas/actions/runs/53207762666) |
| [laravel-inventory](https://github.com/shakaleita/laravel-inventory) | [Passed configured checks](https://github.com/shakaleita/laravel-inventory/actions/runs/53207838791) |
| [shopadmin](https://github.com/shakaleita/shopadmin) | [Passed configured checks](https://github.com/shakaleita/shopadmin/actions/runs/53207845160) |

## Remaining acceptance

Full separate English/Arabic interfaces, real browser interaction and screenshot checks, signed installers, independent security assessments and production acceptance remain open. Continue using synthetic data in the local demonstrations; do not host them as certified production software.