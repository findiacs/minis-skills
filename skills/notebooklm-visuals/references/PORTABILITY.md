# NotebookLM Visuals — Harness Portability Note

This skill is written for the **Minis (OpenMinis) harness** but is portable to other AI harnesses with minimal adaptation.

## Minis-specific paths (replace when porting)

| Minis path | Portable equivalent |
|------------|---------------------|
| `/var/minis/attachments/` | `<project-root>/attachments/` or `$ATTACHMENTS_DIR` |
| `/var/minis/shared/sites/portfolio/evidence/notebooklm/` | `<project-root>/evidence/notebooklm/` |
| `/var/minis/skills/notebooklm-visuals/` | `<skill-root>/` |

## Minis-only tools (replace with portable equivalents)

| Minis tool | Portable equivalent |
|------------|---------------------|
| `read_image` | Any image inspection tool available in the harness (e.g., `read_image`, `PIL.Image.open`) |
| `memory_write` | Project-specific logging or state management |
| `minis-mcp-cli` | Direct MCP client or `nlm` CLI |

## Portable CLI (`nlm`)

The `nlm` CLI (`notebooklm-mcp-cli`) is installed via `pip` and works on any platform:

```bash
pip install notebooklm-mcp-cli
nlm login --manual --file cookies.txt --storage file
nlm infographic create <notebook-id> --focus "<prompt>"
```

No Minis-specific infrastructure required.

## Required environment

- `nlm` CLI on PATH (`pip install notebooklm-mcp-cli`)
- `websocket-client` Python package (for CDP cookie capture)
- `adb` + `websocket-client` for Android cookie capture (optional, for login)

## Files that travel with the skill

All files under `skills/notebooklm-visuals/` are self-contained:
- `SKILL.md` — skill definition
- `agents/openai.yaml` — Codex/agent interface metadata
- `references/PROMPTS-FINDIACS.md` — prompt templates A–D + 4-criteria rubric
- `references/LOGIN.md` — auth & quota guide
- `references/PORTABILITY.md` — this file
- `scripts/mask_watermark.py` — watermark removal (requires `Pillow`)

## Brand configuration

Brand tokens are defined in `references/PROMPTS-FINDIACS.md` (Findiacs) and can be swapped by replacing that file with another brand's `PROMPTS-<BRAND>.md` following the same schema (palette, figures, prompts A–D, rubric).

