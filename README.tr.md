**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

# TM-Creative-Intelligence

**Yapay zeka ajanları için sağlayıcıdan bağımsız evrensel yaratıcı tasarım, UI/UX ve görsel zeka ekosistemi.**

---

## Proje Özeti ve Özellikler

**`TM-Creative-Intelligence`**, AI tasarımlarında sık görülen tekdüzelikleri ("AI slop") **12 Boyutlu Yaratıcı Kalite Motoru**, **Anti-Slop Kapısı**, katı SEO/GEO arayüz ayrımı ve sağlayıcıdan bağımsız görsel adaptörleri (Gemini, OpenAI, Fal.ai, yerel ComfyUI) ile çözer. 9 modülde 32 standart `.skill` içerir (RTL/LTR çift yönlü QA dahil).

---

## Kurulum ve Test

```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
pytest
```

---

## Yapay Zeka Modelleri, API'ler ve Entegrasyonlar

Tüm görsel ve LLM adaptörleri kimlik bilgilerini yalnızca ortam değişkenlerinden okur (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `ANTHROPIC_API_KEY`, `COMFYUI_URL`). Standart rehber için [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) belgesine bakın. [MIT Lisansı](LICENSE) altındadır.

---

## İlgili Araştırmalar ve Makaleler (Molavi.pro)

- **[Creative Intelligence: SEO & GEO Tasarım Entegrasyonu](https://molavi.pro/tr/notes/creative-intelligence-seo-geo-integration)** — Görsel tasarım sistemlerinin SEO ve GEO ile uyumlu entegrasyonu.
- **[TM-Creative-Intelligence: Evrensel Görsel Katman](https://molavi.pro/tr/notes/tm-creative-intelligence-universal-layer)** — 12 boyutlu kalite motoru ve Anti-Slop kapısı mimarisi.
