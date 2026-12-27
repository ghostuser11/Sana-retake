# Sana-retake

**One skill for Claude Code and Codex.** Describe the result in your own words. Sana-retake checks the material you supplied, asks about decisions that change the outcome, and uses the relevant guide for editing, storytelling, interface design or code.

Created by [@ghostuser11](https://github.com/ghostuser11) · Instagram [@kalzhan.erkebulan](https://www.instagram.com/kalzhan.erkebulan/)

## Install

With Node.js, npm and Git available, run this once to install for both Claude Code and Codex across projects.

```sh
npx -y skills add ghostuser11/Sana-retake -g -a claude-code codex -y
```

For just one agent, keep only its name after `-a`. Open a new session. If your agent does not pick the skill automatically, mention **Sana-retake** in your request.

## Try it

> Cut three 30-second vertical clips from this interview. Each should make one complete point. Keep the speaker’s qualifications intact.

> Собери из этих дублей вайн на 25 секунд. Оставь паузу перед последней репликой.

> Көліктің өз дыбысын сақтап, 20 секундтық Reels жаса. Стильді өзің таңда.

“Edit my podcast” could mean a full episode or a few highlights. Sana-retake asks which result you want. If you already specified three clips, it moves straight to selecting moments.

## What ships

| Guide | What the agent checks |
| --- | --- |
| [Editing](skills/sana-retake/references/edit.md) | Timing, shot selection, continuity, dialogue, subtitles and export checks across genres |
| [Story and motion](skills/sana-retake/references/direction.md) | Character decisions, comedy timing, shot continuity and motion comics |
| [Interface design](skills/sana-retake/references/interface.md) | The primary action, responsive layouts and real interaction states |
| [Engineering](skills/sana-retake/references/code.md) | Focused changes, failure paths and regression checks |
| [Interview](skills/sana-retake/references/interview.md) | Which question to ask first and when to stop asking |

The [entry point](skills/sana-retake/SKILL.md) selects guides as needed. The skill uses tools available to your agent. Installing it does not install editors, models or paid services.

## Local video assembly

The optional [rough-cut helper](skills/sana-retake/references/assembly.md) needs Python 3.9+, FFmpeg with libx264 and ffprobe on your PATH. It joins up to 32 SDR shots, keeps the full frame with padding and writes a new 30 fps H.264 MP4 with AAC audio. It does not overwrite the source or an existing output. Inspect the timing and sound before publishing.

The optional [library lookup](skills/sana-retake/references/library.md) can search a separate local index. All built-in guides work without it. No third-party skill collection is bundled.

## Credits

The interview approach draws on [Matt Pocock’s Grill Me and Grilling](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling). Installation uses the [Skills CLI](https://github.com/vercel-labs/skills).

[Instagram · @kalzhan.erkebulan](https://www.instagram.com/kalzhan.erkebulan/)
