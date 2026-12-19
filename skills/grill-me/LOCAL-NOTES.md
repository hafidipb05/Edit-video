# Grill Me — local notes (Muse adaptation)

Installed 19 Dec 2026 at the owner's request. Clone passed without an
execution-risk warning (unlike several earlier skills).

- Upstream: mattpocock/skills, repo version 1.3.2, commit
  `6634aff3416b6cd9cc6ac825ab68349096ff35eb` (19 Dec 2026), MIT.
  Pristine clone at `~/workspace/tools/mattpocock-skills/` — don't edit it.
- `skills/productivity/grill-me/` upstream is only a wrapper
  (`disable-model-invocation: true`, "Call the Skill tool with grilling");
  the procedure lives in `skills/productivity/grilling/`. Both SKILL.md
  files are copied verbatim under this skill's `skills/` folder. The
  upstream `agents/openai.yaml` files were not copied (Codex metadata,
  not used by Muse).
- No hooks, no auto-run. On-demand and user-invoked only, matching
  upstream's `disable-model-invocation: true` on grill-me: start a grilling
  session when the owner asks (grill me / ซักถาม / จี้ถาม) or explicitly agrees
  to one — don't spring it on ordinary requests.

## Muse tool mapping

- Upstream "Call the Skill tool with grilling" → read
  `skills/grilling/SKILL.md` in this folder and follow it.
- Recommended answers: present each frontier question with its recommended
  answer. When a question is a bounded choice, use `muse.create_options`
  so the owner can tap the recommended answer (worded so tapping/yes accepts
  it), with the alternative(s) as other options. Keep rounds readable —
  the owner prefers short messages and one clear choice at a time, so if the
  frontier is large, still number all questions in the round per upstream,
  but keep each question tight.
- Facts lookup: upstream says dispatch a sub-agent for facts. In Muse that
  is `subagent.spawn` for filesystem/tool/web facts; never ask the owner for
  facts that can be looked up.
- Reply in the language the owner uses that turn (usually Thai in the editing
  chat); question format follows upstream (❓ Qn, ➡️ recommended answer).

## Applying it to video editing

Per the owner's Superpowers-for-editing workflow
(`~/workspace/projects/Edit-video/SUPERPOWERS-WORKFLOW.md`), grill-me is
the sharpening step inside brainstorming before a new clip or a new style
category: e.g. topic/hook, style label (A templif / B pikah / C rancang /
D notu / new), length, voiceover, subtitle position, BGM/SFX, Drive
category. Facts (reference analysis, folder contents, specs) get looked up
first; only genuine decisions go to the owner. No rendering or uploading until
she confirms shared understanding — same gate as upstream.

## Related upstream skills not installed

The same repo has `grill-with-docs` (engineering) and many others; only
grill-me + grilling were installed, as requested. Ask the owner before adding
more (and re-run the risk gate if a future clone warns).
