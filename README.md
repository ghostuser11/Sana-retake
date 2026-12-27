# Sana-retake

**One skill for Claude Code and Codex, with 200 practical techniques across 10 areas.** Describe what you want in your language. The agent checks the material first, asks about decisions that change the result, and looks up one or two relevant techniques at a time.

Created by [@kalzhan.erkebulan](https://www.instagram.com/kalzhan.erkebulan/) · [GitHub @ghostuser11](https://github.com/ghostuser11)

## Install the skill and tools

Use standard Node.js 24 LTS with npm and Git. Run this once in a directory without a Sana-retake checkout (macOS, Linux, PowerShell 7 or Command Prompt).

```sh
git clone --depth 1 https://github.com/ghostuser11/Sana-retake.git && node Sana-retake/setup.mjs
```

Already cloned this project? From its folder use `git pull --ff-only && node setup.mjs` to update.

This runs the [installer](setup.mjs) from this repository. It sets up the local toolchain, verifies dependencies, then installs the single skill for Claude Code and Codex across projects. Start a new session. No slash command is required. If your agent does not select the skill, mention Sana-retake in your request.

Allow several GB of free space for downloads and caches. The managed runtime occupied about 1.5 GB on an Apple Silicon Mac with Chrome already installed. The full workflow was tested on that platform. Windows x64 and Linux builds depend on available binaries and system browser libraries and have not been verified here.

### What the installer sets up

| Area | Included |
| --- | --- |
| Code and web | TypeScript, esbuild, React, Playwright, axe-core, local Git review helper |
| Motion and rendering | GSAP, Motion, Remotion, HyperFrames, Sharp, KaTeX |
| 3D | Three.js, React Three Fiber, Drei, Rapier, postprocessing |
| Video and audio | FFmpeg, ffprobe, OpenCV, PySceneDetect, librosa, SoundFile, OpenTimelineIO, subtitle utilities |
| Local speech | faster-whisper with the multilingual Tiny model for draft transcripts |
| Runtime | uv, managed Python 3.12 environments and a Chromium download when no compatible Chrome path is found |

Packages live under `~/.sana-retake/runtime`. Reinstalling refreshes the managed dependencies and the installed skill. Keep your own files outside this directory. No project dependencies, shell startup files or global Python packages are changed. The installer downloads from npm, GitHub, Python package hosts, Hugging Face and, if needed, the Playwright browser CDN. It does not upload your footage.

The guides also cover workflows involving external editors, Blender, Manim, Figma and hosted generation services. Obtain these separately when needed. The installer does not supply accounts, cloud credits, paid applications or provider keys. The bundled techniques describe how to approach a task. They are not 200 standalone applications.

<details>
<summary>Lightweight install, diagnostics and development</summary>

If you already manage your tools, install the skill alone.

```sh
npx -y skills add ghostuser11/Sana-retake -g -a claude-code codex -y
```

This second command **skips tool installation**. The guide files work independently. A previous lightweight install can be upgraded using the full command above.

From a checkout, run `node setup.mjs --doctor` for local diagnostics or `node setup.mjs --tools-only` to provision just the runtime. Run `python3 tests/check.py` for routing and Git tests. With the runtime installed, `python3 tests/check.py --full` also builds test media and runs local browser checks.

</details>

## What to ask

| Request | What the agent should do |
| --- | --- |
| «CRM пишет “Сохранено” даже после ошибки сервера. Исправь, дизайн не меняй» | Trace the actual write and check rejection, recovery and reload. |
| “Design a bilingual dashboard for dispatchers” | Start from the operator’s next action. Test long labels, mobile states and keyboard access. |
| “Animate a 3D product reveal on scroll” | Separate camera motion from object rotation. Check reverse scrolling and reduced motion. |
| «Дай три идеи для мини-драмы. Пока без сценария» | Deliver three premises without starting production. |
| «Көліктің дыбысын сақтап, 20 секундтық Reels жаса» | Build a vertical edit around the supplied engine sound. |

## Explore the ten areas

[Engineering](skills/sana-retake/techniques/code.md) · [Interface QA](skills/sana-retake/techniques/ui.md) · [Visual design](skills/sana-retake/techniques/design.md) · [Motion](skills/sana-retake/techniques/motion.md) · [3D](skills/sana-retake/techniques/space.md) · [Story](skills/sana-retake/techniques/story.md) · [Editing](skills/sana-retake/techniques/edit.md) · [Film genres](skills/sana-retake/techniques/film.md) · [Sound](skills/sana-retake/techniques/sound.md) · [Production tools](skills/sana-retake/techniques/tools.md)

The [entry point](skills/sana-retake/SKILL.md) selects a guide and the [interview](skills/sana-retake/references/interview.md) resolves meaningful tradeoffs. Built-in search works offline. No external skill library is required.

## Verification limits

The [tool runner](skills/sana-retake/references/runtime.md) checks changed lines, local previews and media. Git findings are review leads. Automated UI checks cover two viewport sizes. Speech transcripts need review for names, numbers and mixed languages. The [rough-cut helper](skills/sana-retake/references/assembly.md) joins up to 32 synchronous SDR shots into a new H.264 MP4. A successful decode does not establish editorial quality.

[Instagram · @kalzhan.erkebulan](https://www.instagram.com/kalzhan.erkebulan/)
