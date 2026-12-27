# Sana-retake

**One skill for Claude Code and Codex, with 200 practical techniques across 10 areas.** Describe what you want in your language. The agent checks the material first, asks about decisions that change the result, and looks up one or two relevant techniques at a time.

Created by [@kalzhan.erkebulan](https://www.instagram.com/kalzhan.erkebulan/) · [GitHub @ghostuser11](https://github.com/ghostuser11)

## Install the skill and tools

Run one line in your terminal. No prior Git, Node.js, npm or Python setup is required. These commands run the installer from this repository with your user permissions. Review [install.sh](install.sh) or [install.ps1](install.ps1) first if you prefer.

**macOS or Linux** · Terminal

```sh
curl -fsSL https://raw.githubusercontent.com/ghostuser11/Sana-retake/main/install.sh | sh
```

**Windows x64** · PowerShell

```powershell
irm https://raw.githubusercontent.com/ghostuser11/Sana-retake/main/install.ps1 | iex
```

Open a new Codex or Claude Code session. No slash commands are required. If your agent does not select the skill, mention Sana-retake. Run the same installer to update.

**Requirements** · Internet and several GB of free disk space (allow 8 GB or more for caches and browser downloads). Install your preferred agent separately. The scripts use built-in shell utilities, curl and tar, plus shasum or sha256sum on Unix. They install private [Node.js 26.15.1](https://nodejs.org/dist/v26.15.1/) with npm and [Git 2.56.1](https://github.com/desktop/dugite-native/releases/tag/v2.56.1-1) under `~/.sana-retake/portable-v1` after SHA-256 verification. No administrator rights or global PATH changes are required for these tools.

Tested on Apple Silicon with Chrome installed. Intel macOS, glibc Linux x64/arm64 and Windows x64 are additional targets, unverified on hardware. System libraries for Chromium or native modules may be needed on minimal systems. If a download stops, rerun the command. The 3.09 GB speech model supports resuming partial downloads and is verified locally.

### What the installer sets up

| Area | Included |
| --- | --- |
| Code and web | TypeScript, esbuild, React, Playwright, axe-core, local Git review helper |
| Motion and rendering | GSAP, Motion, Remotion, HyperFrames, Sharp, KaTeX |
| 3D | Three.js, React Three Fiber, Drei, Rapier, postprocessing |
| Video and audio | FFmpeg 9.0.2, ffprobe 9.0.2, OpenCV, PySceneDetect, librosa, SoundFile, OpenTimelineIO, subtitle utilities |
| Local speech | faster-whisper with multilingual Whisper large-v3, CPU INT8, word timestamps and voice activity detection |
| Runtime | uv, managed Python 3.12 environments and a Chromium download when no compatible Chrome path is found |

Packages live under `~/.sana-retake/runtime`. Reinstalling checks the managed dependencies and refreshes the installed skill. Keep your own files outside this directory. No project dependencies, shell startup files or global Python packages are changed. The installer downloads from nodejs.org, npm, GitHub, Python package hosts, Hugging Face and, if needed, the Playwright browser CDN. It does not upload your footage.

The guides also cover workflows involving external editors, Blender, Manim, Figma and hosted generation services. Obtain these separately when needed. The installer does not supply accounts, cloud credits, paid applications or provider keys. The bundled techniques describe how to approach a task. They are not 200 standalone applications.

<details>
<summary>Lightweight install, diagnostics and development</summary>

If you already manage your tools, install the skill alone.

```sh
npx -y skills add ghostuser11/Sana-retake -g -a claude-code codex -y
```

This second command **skips tool installation**. The guide files work independently. A previous lightweight install can be upgraded using the full command above.

With your own compatible Node.js, npm and Git, you can run `node setup.mjs` in the checkout instead. Use `node tests/download.mjs` to test transfer handling. From a checkout, run `node setup.mjs --doctor` for local diagnostics or `node setup.mjs --tools-only` to provision just the runtime. Run `python3 tests/check.py` for routing and Git tests. With the runtime installed, `python3 tests/check.py --full` also builds test media and runs local browser checks.

</details>

## Comparing an improvement

Sana-retake records a baseline and repeats the same checks on the changed version. Ask for a deep review to cover the affected workflow across components, including failures and recovery. For visible changes, compare matched screenshots or media samples. See the [comparison guide](skills/sana-retake/references/comparison.md). Results describe the cases actually tested.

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
