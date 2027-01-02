# Qahera UI Kit — Harness Portability Note

This skill is written for the **Minis (OpenMinis) harness** but is portable to other AI harnesses.

## Portable structure

All files under `skills/qahera-ui/` are self-contained:
- `SKILL.md` — skill definition with workflows
- `manifest.json` — skill metadata (name, version, commands)
- `README.md` / `README.ar.md` — documentation (EN/AR)
- `references/commands/*.md` — command references (audit, compose, pattern, scaffold, theme)
- `references/memory/*.md` — memory/pattern catalogs
- `references/workflows/*.md` — workflow guides (audit, compose, scaffold, theme)

## Portable dependencies

- **CLI**: The skill defines commands (`compose`, `scaffold`, `audit`, `theme`, `pattern`, `render`, `recipe`) that can be mapped to any CLI framework.
- **Design tokens**: Defined in `SKILL.md` (colors, typography, spacing) — portable CSS-in-JS, Tailwind config, or CSS variables.
- **Components**: Canonical Qahera components (Button, Card, Modal, Form, Table, etc.) — portable React/Vue/Svelte components.
- **RTL support**: Built-in (Arabic/English docs).

## Brand configuration

Brand tokens are defined in `SKILL.md` (colors: navy `#0F172A`, teal `#21C3A4`, amber `#F59E0B`, etc.) and can be swapped by updating the token values in the skill definition.

## Portable usage

```bash
# In any harness with a CLI:
qahera compose --screen "login" --theme "dark"
qahera scaffold --component "Card" --variant "elevated"
qahera audit --project "./my-project" --strict
```

