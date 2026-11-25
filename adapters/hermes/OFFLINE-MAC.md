# Mac Studio Offline & Disconnected Mode

Hermes Personal Desktop on `mac-studio` (`~/.hermes/tm-creative-intelligence/`) is deployed as a **fully self-contained offline bundle**:

1. **Zero Server Dependency**: All 32 canonical `SKILL.md` files, `standards/`, `scripts/score_creative_quality.py`, and `integrations/image-providers/` reside locally on the Mac.
2. **Offline Image & Model Fallback**: When the Mac has no internet access or cannot reach the Finland server, `ProviderRegistry` falls back to `LocalComfyUIAdapter` (`COMFYUI_URL`) or local Ollama vision/text models, while UI/UX, Design Tokens, React/Tailwind, and Creative Quality Engine workflows run 100% offline.
3. **Zero Credential Sharing**: Mac `.env` remains completely isolated from server credentials.
