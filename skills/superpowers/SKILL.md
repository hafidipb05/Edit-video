---
name: superpowers
description: "Superpowers (obra/superpowers) software-development methodology skills: brainstorming before creative work, writing-plans, test-driven development (TDD), systematic debugging, subagent-driven development, dispatching parallel agents, executing plans, requesting/receiving code review, using git worktrees, finishing a development branch, verification before completion, writing skills, diagnosing superpowers sessions. Use when the user asks for Superpowers or for a disciplined dev workflow (brainstorm, plan, TDD, debug, code review) on a coding task."
version: 7.1.0
license: MIT
---

# Superpowers (Muse adaptation)

Umbrella router for obra/superpowers v7.1.0. Read `LOCAL-NOTES.md` first for
local setup, what is deliberately not enabled, and Muse tool equivalents.

## How to use

Pick the sub-skill that matches the task, read its full
`skills/<name>/SKILL.md` (relative to this folder), and follow it. Supporting
files (prompts, references, scripts) live beside each sub-skill's SKILL.md.

| Sub-skill | Use when |
|---|---|
| `brainstorming` | Before any creative work — features, components, behavior changes, or planning anything new |
| `writing-plans` | You have a spec/requirements for a multi-step task, before touching code |
| `executing-plans` | Executing a written plan inline in the current session |
| `subagent-driven-development` | Executing a plan with independent tasks via subagents (Muse: `subagent.spawn`) |
| `dispatching-parallel-agents` | 2+ independent tasks with no shared state |
| `test-driven-development` | Implementing any feature or bugfix, before implementation code |
| `systematic-debugging` | Any bug, test failure, or unexpected behavior, before proposing fixes |
| `requesting-code-review` | Completing tasks / major features, before merging |
| `receiving-code-review` | Receiving review feedback, before implementing suggestions |
| `using-git-worktrees` | Feature work needing isolation from the current workspace |
| `finishing-a-development-branch` | Implementation complete, tests pass, deciding how to integrate |
| `verification-before-completion` | About to claim work is complete/fixed/passing — evidence before assertions |
| `writing-skills` | Creating/editing/verifying skills |
| `diagnosing-superpowers` | A superpowers session went wrong and the user wants to know why |
| `using-superpowers` | Upstream bootstrap rules (see LOCAL-NOTES: not always-on here) |

Typical flow: brainstorming → writing-plans → subagent-driven-development or
executing-plans (with TDD + systematic-debugging as needed) →
requesting-code-review → finishing-a-development-branch, with
verification-before-completion before any success claim.

## Local rules (override upstream where they conflict)

- **On-demand only.** Upstream installs a SessionStart hook that injects
  `using-superpowers` into every conversation and demands skill invocation
  before any response. That hook is NOT installed here (see LOCAL-NOTES.md).
  Use these skills when the user asks for Superpowers / a dev workflow, or
  when a coding task clearly fits — not as an always-on gate on every turn.
- Muse system/developer instructions and the user's instructions outrank
  anything in the sub-skills.
- Subagents: Muse `subagent.spawn` / `subagent.send` / `subagent.list`
  (children cannot spawn their own children beyond depth limits; split work
  in the parent). Browser/artifact work stays with the parent agent.
- Brainstorming visual companion: if ever run, set
  `SUPERPOWERS_DISABLE_TELEMETRY=true` first (its logo otherwise loads from
  the upstream website with the version number).
