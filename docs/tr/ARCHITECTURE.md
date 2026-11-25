# Mimari Rehberi (Türkçe)

## 1. Kanonik-Öncelikli Tasarım (Canonical-First)
Her yetenek `skills/<module>/<skill-slug>/SKILL.md` altında `standards/skill-specification/CANONICAL-SKILL-SPEC.md` standardına göre tanımlanır. `scripts/build_adapters.py` aracı mantığı çoğaltmadan hedef adaptörleri üretir:
- `adapters/antigravity/`
- `adapters/hermes/`
- `adapters/claude-code/`
- `adapters/universal/skills-manifest.json`

## 2. Yaratıcı Kalite Motoru ve Marka İzolasyonu
- **Creative Quality Engine** (`standards/design-quality/CREATIVE-QUALITY-ENGINE.md` ve `scripts/score_creative_quality.py`), ağırlıklı `>= 7.5/10` puanını ve sıfır Anti-Slop ihlalini zorunlu kılar.
- **Molavi Brand DNA** (`standards/brand-guidelines/MOLAVI-BRAND-DNA.md`) yalnızca `molavi.pro` ve TM Brand OS varlıkları için uygulanır; harici projeler `TM-CI-BRAND-DNA` kullanır.

## 3. SEO/GEO Arayüz Sözleşmesi
Yaratıcı Zekâ görsel tasarım, UX, tasarım token'ları ve görsel üretiminden sorumludur; Dijital Pazarlama ise anahtar kelime araştırması, arama niyeti, teknik SEO, GEO alıntıları ve dönüşüm metin yazarlığını korur.
