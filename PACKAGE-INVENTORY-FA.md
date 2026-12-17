# فهرست بسته کامل نسخه ۷٫۹٫۱۰

این مخزن شامل سورس وب/PWA و ساخت اندروید با Capacitor است.

- `web/index.html`: نمای دسکتاپ دسته‌بندی‌شده.
- `web/mobile-index.html`: نمای موبایل دسته‌بندی‌شده.
- `web/app.js`: موتور تحلیل، فرصت‌یابی، جلسات، فیلترها و اعلان‌ها.
- `web/trading-session-core.js`: منطق جلسه و چرخش نامزدها.
- `web/sw.js`: Service Worker با کلید کش جدید نسخه ۷٫۹٫۱۰.
- `scripts/`: ساخت وب، آماده‌سازی اندروید و آزمون‌های انتشار.
- `native/android/`: پل بومی اندروید.
- `.github/workflows/build-android.yml`: گردش‌کار ساخت APK.
- `CHANGELOG-FA.md`, `AUDIT-FA.md`, `VALIDATION-FA.md`: مستندات پروژه.

فایل APK از پیش کامپایل‌شده در بسته نیست؛ GitHub Actions برای ساخت نسخه Debug پیکربندی شده است.
