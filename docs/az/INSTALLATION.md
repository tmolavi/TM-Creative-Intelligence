# Quraşdırma və Yerləşdirmə Bələdçisi (Azərbaycan dili)

## İlkin Tələblər
- Python 3.10+
- `pytest` (avtomatlaşdırılmış testlər üçün)
- Yerli `.env` faylında istəyə bağlı açarlar (heç vaxt Git-ə əlavə edilmir): `GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `COMFYUI_URL`

## Addım 1: Klonlama və Yerli Yoxlama
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/validate_i18n.py
python3 scripts/build_adapters.py
pytest
```

## Addım 2: Hədəf Mühitlərə Quraşdırma
1. **Antigravity**:
   `cp -r adapters/antigravity/tm-creative-intelligence ~/.gemini/config/skills/`
2. **Main Hermes (Server)**:
   `cp -r adapters/hermes/creative/tm-creative-intelligence ~/.hermes/skills/creative/`
3. **Hermes Personal Desktop (Mac)**:
   `scp -r adapters/hermes/creative/tm-creative-intelligence mac-studio:~/.hermes/skills/creative/`

> **Təhlükəsizlik Qaydası**: Mühitlər arasında heç vaxt `.env`, `auth.json` və ya API açarlarını kopyalamayın.
