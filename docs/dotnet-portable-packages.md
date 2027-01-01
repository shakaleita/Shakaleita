# DS9 .NET portable application builds

[English profile](../README.md) · [الملف العربي](../README.ar.md)

## Download the verified pilot

[Inventory Management — Windows x64 and Linux x64](https://github.com/shakaleita/Inventory-management/actions/runs/53211403751)

Open the successful run, choose the appropriate artifact and extract the outer ZIP, then the application ZIP or tar.gz. Keep the entire application directory together. On Windows open Start-Workspace.cmd; on Linux run ./start-workspace.sh (or chmod +x start-workspace.sh DS9 first if needed). The temporary local address and access key appear in the terminal. Try the guided tour before working with synthetic records.

Self-contained builds include the required .NET runtime and need no .NET SDK. They are unsigned portable applications, not signed installers; native operating-system dependencies can still be necessary. Never bypass operating-system security warnings or use an untrusted copy. The SHA-256 sidecar detects differences from the published archive but is not a digital signature. The pilot artifacts expire on 15 January 2027; GitHub sign-in may be required.

## All eighteen projects

Each repository has a Portable application packages workflow for Windows x64 and Linux x64. Automatic builds publish, exercise and archive the executable in CI without retaining a downloadable artifact. A repository maintainer may manually run that workflow with upload_packages enabled to retain its ZIP/tar.gz and SHA-256 sidecar for seven days. This avoids repeatedly storing large binaries. Review the GitHub account's artifact-storage allowance before enabling uploads across the collection.

Source ZIP downloads remain available directly from the profile and require .NET 10 SDK. See each repository's Actions tab for its current verification result. These are single-user local demonstration applications; never enter real clinical, student, employee or payment records. No public deployment, signed installer or independent production security certification is implied.

## العربية

تتوفر حزم تجريبية محمولة لنظامي ويندوز ولينكس (64 بت) لمشروع إدارة المخزون عبر رابط الاختبار أعلاه. فك ضغط الحزمة بالكامل وشغّل Start-Workspace.cmd على ويندوز أو start-workspace.sh على لينكس. لا تحتاج الحزمة ذاتية الاحتواء إلى حزمة تطوير .NET، لكنها غير موقعة رقمياً وقد تتطلب مكتبات نظام التشغيل الأصلية. تنتهي صلاحية حزم الاختبار في 15 يناير 2027 وقد يتطلب التحميل تسجيل الدخول إلى GitHub.

أضيف مسار بناء الحزم لجميع مشاريع C# الثمانية عشر. يفحص البناء الآلي الملفات التنفيذية، ويمكن لمالك المستودع طلب حفظ حزمة قابلة للتحميل لمدة سبعة أيام بتفعيل upload_packages. لا تعني الاختبارات الجاهزية الإنتاجية. استخدم بيانات اصطناعية فقط.
