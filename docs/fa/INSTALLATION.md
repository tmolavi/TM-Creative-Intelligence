<div dir="rtl">

# راهنمای نصب و استقرار (فارسی)

## پیش‌نیازها
- Python 3.10 یا بالاتر
- `pytest` برای اجرای تست‌های خودکار
- کلیدهای اختیاری در `.env` محلی (هرگز در گیت ذخیره نشود): `GEMINI_API_KEY`، `OPENAI_API_KEY`، `FAL_KEY`، `COMFYUI_URL`

## گام ۱: کلون و اعتبارسنجی محلی
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/validate_i18n.py
python3 scripts/build_adapters.py
pytest
```

## گام ۲: نصب در سه محیط اجرایی
۱. **Antigravity**:
   `cp -r adapters/antigravity/tm-creative-intelligence ~/.gemini/config/skills/`
۲. **Main Hermes (سرور)**:
   `cp -r adapters/hermes/creative/tm-creative-intelligence ~/.hermes/skills/creative/`
۳. **Hermes Personal Desktop (مک)**:
   `scp -r adapters/hermes/creative/tm-creative-intelligence mac-studio:~/.hermes/skills/creative/`

> **قانون امنیتی**: هرگز فایل‌های `.env`، `auth.json` یا کلیدهای API را بین محیط‌ها کپی نکنید.

</div>
