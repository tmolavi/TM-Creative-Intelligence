<div dir="rtl">

# دليل التثبيت والنشر (العربية)

## المتطلبات الأساسية
- Python 3.10 أو أحدث
- `pytest` لتشغيل حزمة الاختبارات
- مفاتيح تشغيل اختيارية في `.env` المحلي (لا تُرفع إلى Git مطلقاً): `GEMINI_API_KEY`، `OPENAI_API_KEY`، `FAL_KEY`، `COMFYUI_URL`

## الخطوة 1: الاستنساخ والتحقق المحلي
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/validate_i18n.py
python3 scripts/build_adapters.py
pytest
```

## الخطوة 2: التثبيت في البيئات الثلاث
1. **Antigravity**:
   `cp -r adapters/antigravity/tm-creative-intelligence ~/.gemini/config/skills/`
2. **Main Hermes (الخادم)**:
   `cp -r adapters/hermes/creative/tm-creative-intelligence ~/.hermes/skills/creative/`
3. **Hermes Personal Desktop (Mac)**:
   `scp -r adapters/hermes/creative/tm-creative-intelligence mac-studio:~/.hermes/skills/creative/`

> **قاعدة أمنية**: لا تنسخ أبداً ملفات `.env` أو `auth.json` أو مفاتيح API بين البيئات.

</div>
