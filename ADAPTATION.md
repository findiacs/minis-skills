# Adaptation notes

Upstream: <https://github.com/mattpocock/skills> at commit
`688f28b1fffc493a91d0d92f4a41ec1a8a853194` (2026-12-23), MIT, Copyright (c) 2026 Matt Pocock.
Ported to Minis on 2026-12-27.

## What was changed, and where

### 1. Frontmatter for the Minis contract (all 17 skills)

Minis reads `name` (must match the folder) plus one physical-line `description`; anything
else is ignored or breaks parsing. So every `SKILL.md` carries only those two keys:

- removed `disable-model-invocation: true` (grilling family, ask-matt, setup-matt-pocock-skills,
  to-spec, to-tickets, implement, retro, handoff, wait-what);
- removed `argument-hint` (handoff) and the `metadata` block (pr — its credits live in
  `pr/CREDITS.md` and in the upstream file);
- descriptions that contained a colon were reworded with an em dash or period:
  `setup-matt-pocock-skills`, `to-spec`, `code-review`, `wait-what`;
- dropped `agents/openai.yaml` (Codex interface metadata, no meaning for Minis).

### 2. "Call the Skill tool" rewritten to reading the skill file

Minis has no Skill tool; skills are loaded by reading `/var/minis/skills/<name>/SKILL.md`.

| Skill | Upstream instruction | Minis instruction |
|---|---|---|
| `grill-me` | Call the Skill tool with "grilling". | Read `/var/minis/skills/grilling/SKILL.md` and follow it. |
| `grill-with-docs` | Call the Skill tool twice, for "grilling" and "domain-modeling". | Read `/var/minis/skills/grilling/SKILL.md` and `/var/minis/skills/domain-modeling/SKILL.md`, and follow both. |
| `implement` | Call the Skill tool with "tdd" … / "code-review" … | Read `/var/minis/skills/tdd/SKILL.md` … / `/var/minis/skills/code-review/SKILL.md` … |
| `tdd` | call the Skill tool with "codebase-design" for the vocabulary | read `/var/minis/skills/codebase-design/SKILL.md` for the vocabulary |
| `retro` | Call the Skill tool with `writing-for-agents` … | Read `/var/minis/skills/writing-for-agents/SKILL.md` … |
| `handoff` | … which skills the next agent should call the Skill tool for. | … which skills the next agent should read: `/var/minis/skills/<name>/SKILL.md`. |

### 3. `grilling` — the `user_ask` card (the main harness adaptation)

Appended to `grilling/SKILL.md`:

> In Minis a round can pop up as a card instead of plain text: the `user_ask` tool. Use it
> when the round has at most 4 questions and each one is a closed choice: 2-4 options, the
> recommended answer first, labels of 12 characters or fewer, the detail in each option's
> `description` (the card adds Other, a note and "You decide"). Put the one-line title in
> `question` and keep the context in the chat message before the call. Open-ended questions,
> multi-paragraph bodies and rounds over 4 questions stay in the text format above. Then
> wait for the answers as before.

Why a note instead of a rewrite: the upstream format (❓ Q1 … ➡️ recommended answer) is
multi-paragraph and open-ended; the Minis card caps at 4 questions and 12-character labels,
so it fits closed choices only. Upstream keeps this harness-specific preference out of the
shared skill on purpose (`.out-of-scope/native-question-tool.md`); a port is where it belongs.

### 4. `handoff` — save location

Upstream saves to the OS temp directory (`$TMPDIR` / `/tmp`). Minis sees only its own
folders, so the port saves under `/var/minis/workspace/` and gives the user the
`minis://workspace/<file>` link.

### 5. `domain-modeling` refreshed

Taken from the pinned upstream commit, which adds the "Qualify generic nouns" section the
December 16 install did not have. Bodies are otherwise identical.

### 6. Sub-agents

`code-review` and `codebase-design` (plus `ask-matt`'s phase-boundaries table) talk about
sub-agents with a fresh context window. In Minis that is the `subagent_task` tool; the
text is unchanged, the mapping is stated here.

## Skills whose body is unchanged from upstream

`ask-matt`, `setup-matt-pocock-skills`, `to-spec`, `to-tickets`, `code-review`, `pr`,
`diagnosing-bugs`, `codebase-design`, `wait-what`, `domain-modeling` — only the frontmatter
differs. The body edits are the ones listed in sections 2-4.
