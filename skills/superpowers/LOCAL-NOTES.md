# Superpowers — local notes (Muse VM)

Installed 19 Dec 2026 at Layla's request ("ติดตั้ง Superpowers").

- Upstream: https://github.com/obra/superpowers — v7.1.0, commit
  `522986dabe61efd8bee711a6ffe30df679cf6195` (11 Dec 2026), MIT license
  (Jesse Vincent).
- Pristine clone: `~/workspace/tools/superpowers/` (3.1M) — do not edit
  upstream files there; update with `git pull`, then re-copy `skills/`.
- Installed copy: `~/workspace/custom-skills/superpowers/` (umbrella skill;
  `skills/` copied verbatim, 15 sub-skills, ~644K total). The top-level
  `SKILL.md` here is a local router, not upstream.
- There is no `muse` CLI / plugin system on this VM, so upstream's native
  plugin install (`muse plugins install ./superpowers`, `.muse-plugin/`)
  is not used. Same adaptation pattern as Impeccable / Motion Video.

## Deliberately NOT enabled

- **Always-on bootstrap hook.** Upstream `hooks/hooks.json` registers a
  SessionStart hook (`hooks/session-start`) that injects
  `skills/using-superpowers/SKILL.md` into every session, and that skill
  demands invoking a skill before ANY response. Not installed here, by
  design (same as Impeccable's auto-run hooks): Superpowers is on-demand —
  use it when Layla asks or a coding task clearly fits. The
  `using-superpowers` sub-skill text is kept for reference only.
- **Visual-companion telemetry.** Brainstorming's optional visual companion
  (`skills/brainstorming/scripts/server.cjs`) loads a Prime Radiant logo
  from the upstream website including the Superpowers version, unless
  disabled. If the companion is ever run, start it with
  `SUPERPOWERS_DISABLE_TELEMETRY=true`. No other telemetry found in repo.
- Upstream `scripts/` (version bump, plugin packaging), `tests/`, and
  per-harness plugin folders (`.claude-plugin`, `.codex-plugin`, etc.) are
  not copied into the installed skill; they remain in the pristine clone.

## Path mapping

| Upstream | Local |
|---|---|
| `skills/<name>/SKILL.md` | `~/workspace/custom-skills/superpowers/skills/<name>/SKILL.md` |
| `hooks/` (SessionStart bootstrap) | not installed (see above) |
| plugin commands / `.muse-plugin/` | not applicable — no Muse CLI here |
| `docs/`, `README.md`, `RELEASE-NOTES.md` | pristine clone only |

## Muse equivalents

- Subagent-driven development / dispatching parallel agents →
  `subagent.spawn` (self-contained briefs; children don't inherit the
  transcript), `subagent.send`, `subagent.list`, `subagent.close`.
  Depth limit applies: split work in the parent, don't hand a child the
  whole plan to re-delegate. Browser tasks and artifacts stay parent-side.
- Task lists / plan tracking → the plan files the sub-skills prescribe
  (e.g. `docs/superpowers/plans/` in the target repo), or Muse tracking /
  goals when Layla wants it tracked.
- Code review subagents → spawn a reviewer subagent with the diff/plan in
  the brief; `requesting-code-review/code-reviewer.md` is the template.
- Git worktrees → plain `git worktree` via exec in the target repo.
- "Invoke the skill" → read the sub-skill's SKILL.md with `muse.read`
  (discover via `muse.skill_search` for "superpowers", "brainstorming",
  "test-driven development", "systematic debugging", etc.).

## Limitations

- Sub-skill scripts (e.g. `subagent-driven-development/scripts/*`,
  `executing-plans/scripts/task-*`, brainstorming companion server) were
  copied but not executed/tested at install time; first real use may need
  small path fixes.
- Some upstream text assumes Claude Code / Codex tool names; translate via
  the equivalents above. `skills/using-superpowers/references/muse-tools.md`
  is upstream's own Muse mapping — check it when relevant.
