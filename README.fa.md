<div dir="rtl" align="right">

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

# هوش خلاقیت مولوی (`TM-Creative-Intelligence`)

**اکوسیستم جامع هوش طراحی، تجربه کاربری و تولید بصری مستقل از ارائه‌دهنده برای ایجنت‌های هوش مصنوعی.**

---

## معرفی و مسئله‌ای که حل می‌کند

بسیاری از خروجی‌های طراحی هوش مصنوعی دچار الگوهای تکراری ("AI Slop")، تایپوگرافی ضعیف و اسکریپت‌های وابسته به یک سرویس‌دهنده هستند. **`TM-Creative-Intelligence`** با ارائه **موتور کیفیت خلاقیت ۱۲ بعدی**، **دروازه ضد-اسلاپ (Anti-Slop Gate)**، جداسازی دقیق مرزهای سئو/GEO (`SEO-GEO-CREATIVE-INTERFACE.md`) و آداپتورهای مستقل تصویر (Gemini، OpenAI، Fal.ai، ComfyUI محلی)، خروجی‌های طراحی حرفه‌ای تولید می‌کند.

---

## ماژول‌ها و نصب

شامل ۳۲ مهارت استاندارد در ۹ ماژول: UI/UX، طراحی بصری، هوش تصویر، طراحی وب، مهندسی دیزاین (Tailwind v4 / shadcn)، موشن، برند، QA خلاقیت (پشتیبانی RTL/LTR) و پژوهش طراحی.

```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
pytest
```

---

## مدل‌های هوش مصنوعی، APIها و یکپارچه‌سازی‌ها

تمامی آداپتورهای تصویر و بینایی در `integrations/image-providers/adapters.py` کلیدها را فقط از متغیرهای محیطی (`GEMINI_API_KEY`، `OPENAI_API_KEY`، `FAL_KEY`، `ANTHROPIC_API_KEY`، `COMFYUI_URL`) می‌خوانند. سند [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) را ببینید. تحت مجوز [MIT](LICENSE) منتشر شده است.

---

## پژوهش‌ها و مقالات مرتبط در Molavi.pro

- **[ادغام سیستم طراحی با سئو و GEO](https://molavi.pro/fa/notes/creative-intelligence-seo-geo-integration)** — نحوه هم‌افزایی طراحی بصری با سئو و GEO بدون آسیب به خزش‌پذیری معنایی.
- **[TM-Creative-Intelligence: لایه خلاقیت جهانی برای ایجنت‌ها](https://molavi.pro/fa/notes/tm-creative-intelligence-universal-layer)** — معرفی موتور کیفیت ۱۲ بعدی و دروازه ضد-اسلاپ.

</div>
