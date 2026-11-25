# Installation & Deployment Guide (English)

## Prerequisites
- Python 3.10+
- `pytest` (for running the verification suite)
- Optional runtime keys in your local `.env` (never committed): `GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `COMFYUI_URL`

## Step 1: Clone & Verify Locally
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/validate_i18n.py
python3 scripts/build_adapters.py
pytest
```

## Step 2: Install into Target Environments
1. **Antigravity**:
   `cp -r adapters/antigravity/tm-creative-intelligence ~/.gemini/config/skills/`
2. **Main Hermes (Server)**:
   `cp -r adapters/hermes/creative/tm-creative-intelligence ~/.hermes/skills/creative/`
3. **Hermes Personal Desktop (Mac)**:
   `scp -r adapters/hermes/creative/tm-creative-intelligence mac-studio:~/.hermes/skills/creative/`

> **Security Rule**: Never copy `.env`, `auth.json`, or API keys between environments.
