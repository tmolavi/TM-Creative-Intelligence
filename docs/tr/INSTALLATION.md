# Kurulum ve Dağıtım Rehberi (Türkçe)

## Ön Koşullar
- Python 3.10+
- `pytest` (doğrulama test paketi için)
- Yerel `.env` içinde isteğe bağlı çalışma zamanı anahtarları (asla Git'e eklenmez): `GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `COMFYUI_URL`

## Adım 1: Klonlama ve Yerel Doğrulama
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/validate_i18n.py
python3 scripts/build_adapters.py
pytest
```

## Adım 2: Hedef Ortamlara Kurulum
1. **Antigravity**:
   `cp -r adapters/antigravity/tm-creative-intelligence ~/.gemini/config/skills/`
2. **Main Hermes (Sunucu)**:
   `cp -r adapters/hermes/creative/tm-creative-intelligence ~/.hermes/skills/creative/`
3. **Hermes Personal Desktop (Mac)**:
   `scp -r adapters/hermes/creative/tm-creative-intelligence mac-studio:~/.hermes/skills/creative/`

> **Güvenlik Kuralı**: Ortamlar arasında asla `.env`, `auth.json` veya API anahtarı kopyalamayın.
