# Skills for Minis by Findiacs

A Minis-flavoured port of [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT):
17 skills taken from upstream commit `688f28b1fffc493a91d0d92f4a41ec1a8a853194`, adapted to the
Minis harness (in-chat `user_ask` cards, `/var/minis/skills` paths, `/var/minis/workspace`
handoff).

Upstream remains the source of truth for what the skills say. This repo carries the Minis
adaptations only — the complete list is in [ADAPTATION.md](ADAPTATION.md).

## Skills

| Skill | Upstream path | What it does |
|---|---|---|
| `ask-matt` | `engineering/ask-matt` | Router: which skill or flow fits the situation |
| `grill-me` | `productivity/grill-me` | Relentless interview to sharpen a plan or design |
| `grill-with-docs` | `engineering/grill-with-docs` | Grilling that also builds GLOSSARY.md and ADRs |
| `grilling` | `productivity/grilling` | The interview primitive behind the grill skills |
| `domain-modeling` | `engineering/domain-modeling` | Sharpen the domain model while designing |
| `to-spec` | `engineering/to-spec` | Turn the conversation into a spec (the old `to-prd`) |
| `to-tickets` | `engineering/to-tickets` | Split a spec into tracer-bullet tickets with blocking edges |
| `implement` | `engineering/implement` | Build a ticket or spec, driving TDD and code-review |
| `code-review` | `engineering/code-review` | Two-axis review (Standards + Spec) since a fixed point |
| `tdd` | `engineering/tdd` | Red-green-refactor and what makes a test worth keeping |
| `diagnosing-bugs` | `engineering/diagnosing-bugs` | Diagnosis loop for hard bugs and regressions |
| `codebase-design` | `engineering/codebase-design` | Deep-module vocabulary: seam, interface, depth |
| `setup-matt-pocock-skills` | `engineering/setup-matt-pocock-skills` | Per-repo setup: issue tracker, triage labels, domain docs |
| `retro` | `engineering/retro` | Retrospective on the agent's environment after a session |
| `pr` | `engineering/pr` | The shape of a pull request body |
| `handoff` | `productivity/handoff` | Compact the conversation into a handoff document |
| `wait-what` | `productivity/wait-what` | Re-pitch a message that did not land |

## Install in Minis

Copy the skill folders into `/var/minis/skills/`:

```sh
cp -r skills/* /var/minis/skills/
sh /var/minis/shared/tools/sync-skills.sh   # rebuilds INDEX.md and the mirrors
```

`grill-me` and `grill-with-docs` expect `grilling` (and `domain-modeling`) to be
installed beside them; `implement` expects `tdd` and `code-review`; `retro` expects
`writing-for-agents` (not in this port, install it from upstream); `tdd` refers to
`codebase-design`.

## What changed vs upstream

- Frontmatter reduced to the Minis contract: `name` + a single-line `description`
  (`disable-model-invocation`, `argument-hint` and `metadata` removed; `agents/openai.yaml`
  dropped).
- Cross-skill calls: "Call the Skill tool with X" rewritten to "Read
  `/var/minis/skills/X/SKILL.md`" (Minis has no Skill tool).
- `grilling`: a Minis harness note at the end of the skill sends rounds of at most 4 closed
  questions through the `user_ask` card; open questions and longer rounds stay in the text
  format.
- `handoff`: the document is saved under `/var/minis/workspace/` instead of the OS temp dir.
- `domain-modeling`: refreshed to the upstream version at the pinned commit (adds "Qualify
  generic nouns").
- Sub-agent mentions map to the Minis `subagent_task` tool.

Details and the per-skill list: [ADAPTATION.md](ADAPTATION.md).

## Licence and credit

MIT — see [LICENSE](LICENSE), Copyright (c) 2026 Matt Pocock. The skills are his work;
the Minis adaptations (and any mistake in them) are Findiacs'.

## Colophon

Skills for Minis · un portage Findiacs
github.com/findiacs · v1.0.0
