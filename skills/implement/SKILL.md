---
name: implement
description: Implement a piece of work based on a spec or set of tickets.
---

Implement the work described by the user in the spec or tickets.

If the user passes a ticket reference, fetch it (and its spec, if any) from the issue tracker and state its title before starting. If the reference is ambiguous, ask.

Read /var/minis/skills/tdd/SKILL.md and follow it where possible, at pre-agreed seams.

Run typechecking regularly, single test files regularly, and the full test suite once at the end.

Once done, commit your work to the current branch.

Then read /var/minis/skills/code-review/SKILL.md and run the review on all commits made in this session. Commit any fixes on top.
