# Security Policy

## Reporting a Vulnerability
If you discover a security issue, credential leak, or unsafe adapter behavior in `TM-Creative-Intelligence`, please report it privately to the project owner (Taqi Molavi, `molavi.pro`).

## Security Invariants
- **Zero Hardcoded Secrets**: Never commit API keys, OAuth tokens, `.env` files, SSH keys, or session files.
- **Environment Isolation**: Adapters for Antigravity, Main Hermes, and Hermes Personal Desktop must never copy credentials across machines.
- **Safe Local Execution**: All provider adapters read credentials strictly from environment variables at runtime.
