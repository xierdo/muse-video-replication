# Muse Video 1:1 Replication

Reverse-engineer a reference video into a Meta Muse Video prompt package.

Method source: Eric (@LiEvancool), "用 Muse 1:1 复刻爆款视频｜实拆 10 条案例，4 步法与 5 个硬坑（附模板和指令）", 2026-12-07. The author dissected 10 samples and ran 23 prompt checks. The "90%+ fidelity" claim in the article is the author's own statement and is unverified.

## What it does

- Measures a reference video with ffprobe and ffmpeg (resolution, exact duration, frame rate, audio, cut points)
- Reads framing and flaws frame by frame on a 10% grid
- Routes by shot type into two prompt templates: micro-physiology for close-ups and selfies, strong-verb for full-body dance, multi-cut and segmented clips
- Delivers a prompt package: teardown summary, Plan A (image-to-video, first-frame driven), Plan B (text-to-video), plus a clean first-frame prompt when needed
- Fixes a drifted output with targeted rework: change only the 1–2 paragraphs that caused the drift, with a change log
- Documents the 5 Muse pitfalls (including Chinese filenames in reference images triggering HTTP 400, and the 10-second hard cap) and how to work around them

## Layout

- `SKILL.md` — the workflow, rules, and when not to use it
- `skill.yaml` — skill metadata for Muse
- `references/prompt-templates.md` — the two prompt templates
- `references/forensics.md` — ffprobe and ffmpeg commands
- `references/pitfalls.md` — the 5 pitfalls, the abstract-word translation table, and first-frame traps

## Use

Use it with an agent that reads `SKILL.md`. Give the agent a reference video and ask for a Muse prompt package, or give it a Muse output that drifted and ask for targeted rework.

Only use original creators and your own products as replication targets. Do not replicate another person's likeness or video for posting.
