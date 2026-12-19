# Short Clip From a Reference

## Read the reference first

- Tell an account reference from a single video reference. An account gives the general style, format and topic, and a single video also sets the hook, scene order and duration to match.

- Open the reference and note what you actually saw, such as the hook, on screen text, scene flow, colours, pacing, duration and call to action. Keep that separate from what you only inferred from a title or account page.

- Stop retrying a reference that hits a sign up wall or login block. Build from the title, theme and any style you already saw, and say plainly in the delivery that it follows the theme and style rather than copying the original scene by scene.

- Ask the user to upload the original video only when an exact scene by scene match matters. Deliver a usable style version in the same turn instead of leaving the user waiting on access you may never get.

- Imitate the structure and style with original wording. Do not reproduce the reference script, caption or on screen text verbatim.

## Plan the clip before building

- Match the requested or reference duration on the first full version. A shorter cut is a labelled short version, never a silent substitute for the full length the user asked for.

- Write the scene list first, in the language the user is writing in, with the hook in the first scene and the call to action last. When the user wants a voiceover, write one short spoken line per scene alongside it.

- Keep product names, prices and calls to action generic or clearly example values until the user confirms the product is theirs and gives their own text. A reference account is not proof the user owns it.

- Generate any voiceover before assembling the video, following [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md), and time the scenes and subtitles to the real audio length. Trim or extend the script when the audio misses the target duration by more than a few seconds.

## Build and verify

- Build vertical at 1080 by 1920 with large legible text, and keep key text clear of the bottom caption area and the right hand button column of the destination app.

- Burn in subtitles synced to the voiceover when the user asks for voiceover, unless they ask for clean video. Split long lines so no subtitle covers the main visual.

- Verify the finished file with `ffprobe` through `muse.exec` for duration, dimensions and an audio stream, and extract frames with `ffmpeg` to check with `muse.read` that text is not clipped and each scene reads clearly.

- Keep the build script, voiceover, caption text and final clip together in one workspace folder, so a later text, voice or duration change reuses them instead of starting over.

## Deliver the package

- Lead with the finished clip in the user's language. When the package includes a voiceover or caption, give the script and a ready to copy caption in chat and as a text file, with hashtags that fit the topic.

- State any limit in one short line, such as a blocked reference or an imperfect synthetic voice in that language. Do not bury the clip under process detail.

- End with one clear next choice, such as keeping this version or swapping in the user's own product and text. Do not stack a cover, a hook pack and a weekly routine on top of choices the user has not answered yet.

- Add a cover image or posting checklist only when the user asks for a posting package or accepts that offer. Use [Social Publishing](/opt/muse/skills/social-publishing/SKILL.md) when they then want the clip posted.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [TikTok](https://www.tiktok.com/) for opening a reference account or video the user linked. Carry the exact link the user gave into `browser.browse` and verify the hook, duration and scene flow there.

## Alternatives for better results

- Offer a second hook on the same build when the first clip lands, since changing only the opening scene and line is cheap once the script, voice and scenes exist.

- Suggest a trending sound at low volume under the voiceover at upload time, so the voice stays clear while the post still rides the sound.
