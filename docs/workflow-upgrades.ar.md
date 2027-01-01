<div dir="rtl" align="right">

# الحلول الرقمية 9 — تطوير مسارات العمل

[English](workflow-upgrades.md) · [معرض المشاريع](https://github.com/shakaleita)

مرحلة تطوير هندسية وليست شهادة جاهزية إنتاجية. استخدم البيانات الاصطناعية محلياً، واتبع متطلبات المصادقة والإعداد الخاصة بكل مشروع.

## تطبيقات .NET الثمانية عشر

يمكن معاينة دفعة من 1 إلى 100 عملية تغيّر البيانات ثم اعتمادها بعد التحقق من الحالة والبصمة. أوقف الجلسة النشطة أولاً واستخدم ملف JSON وفق أمثلة المشروع. البصمة ليست توقيعاً رقمياً، والتخزين المحلي غير مشفّر.

</div>

```powershell
dotnet run --file app/DS9.cs -- --plan batch.json
dotnet run --file app/DS9.cs -- --apply batch.json PLAN_SHA256
```

<div dir="rtl" align="right">

استبدل PLAN_SHA256 بالبصمة الناتجة عن المعاينة. تُرفض الدفعة عند وجود عملية غير صالحة أو تغيّر الحالة. قد تنشئ المعاينة مجلد العمل وملف القفل دون إضافة سجلات العمل.

## تطوير التطبيقات الأخرى

- [SupportDesk](https://github.com/shakaleita/supportdesk-saas): تحديث حالات التذاكر دفعة واحدة مع الحفاظ على إسناد الموظفين. — `POST /api/tickets/batch-status`
- [TeamTask](https://github.com/shakaleita/teamtask): تحديث حالات المهام مع التراجع عند التعارض وسجل التغييرات. — `POST /api/tasks/batch-status`
- [RecruitFlow](https://github.com/shakaleita/recruitflow): تحديث مراحل التوظيف باختيار المستخدم دون قرارات توظيف آلية. — `POST /api/candidates/batch-stage`
- [BizFlow ERP](https://github.com/shakaleita/bizflow-erp): استلام 1 إلى 50 أمر شراء دفعة واحدة دون تكرار الاستلام. — `POST /api/purchase-orders/batch-receive`
- [AgentHub](https://github.com/shakaleita/agenthub-api): اختبار حتى 50 حالة دون حفظ سجل التنفيذ. — `POST /api/agents/{id}/evaluate`
- [InvoicePilot](https://github.com/shakaleita/invoicepilot): تحديث حالات الفواتير دفعة واحدة مع حماية الفواتير النهائية. — `POST /api/invoices/batch-status`
- [KnowBase](https://github.com/shakaleita/KnowBase-Document-Search): معاينة الاستعادة وربطها ببصمة المحتوى الحالي. — `GET /api/documents/{id}/restore-preview/{revision_id}`
- [PulseChat](https://github.com/shakaleita/PulseChat-Real-Time-Messaging): استرجاع الرسائل الفائتة حسب الغرفة ومعرّف آخر رسالة. — `GET /api/rooms/{room}/catch-up`
- [PageCraft](https://github.com/shakaleita/PageCraft-Headless-CMS): التحقق من الإصدار والحالة قبل نشر عدة صفحات. — `POST /api/pages/batch-publish`
- [UptimePilot](https://github.com/shakaleita/UptimePilot-API-Monitoring): تجميع الفحوص الفاشلة المرصودة دون ادعاء قياس الانقطاع المستمر. — `GET /api/monitors/{id}/incidents`
- [TeamForge](https://github.com/shakaleita/teamforge-saas): المهام المفتوحة والمتأخرة وغير المسندة مع قائمة أولويات. — `GET /api/workspace-review?workspace=NAME`
- [HelpBot](https://github.com/shakaleita/helpbot-widget): بصمة المراجعة تمنع استبدال المحتوى بتعديل قديم. — `GET /api/faqs/{id}/review; PUT /api/faqs/{id}`
- [Laravel Inventory](https://github.com/shakaleita/laravel-inventory): تسوية المخزون وفق الرصيد المتوقع مع تسجيل الحركات. — `POST /api/products/batch-adjust`
- [ShopAdmin](https://github.com/shakaleita/shopadmin): تحديث حالات الطلبات وفق مراحل التنفيذ المسموح بها. — `POST /api/orders/batch-status`
- [Legacy SOAP lab](https://github.com/shakaleita/Beautyfort-API): مقارنة ملفات اصطناعية محلية فقط؛ التكامل التاريخي معطّل. — `python lab/mock_inventory.py compare reference.xml incoming.xml`

تتضمن NexaCRM وSupportDesk وTeamTask واجهة لمراجعة التحديثات المجمّعة قبل إرسالها. راجع دليل المشروع الإنجليزي ووثائق API لمعرفة الحقول المطلوبة. لا تعني الاختبارات الآلية أو التحليل الساكن اكتمال اختبارات الأمان أو الجاهزية الإنتاجية أو التعريب الكامل للواجهات.

</div>
