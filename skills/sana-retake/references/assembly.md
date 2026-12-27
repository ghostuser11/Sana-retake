# Straight-cut helper

Write a UTF-8 JSON list beside the source files or use paths relative to that list. Each object selects one half-open interval in seconds from one local source.

```json
[{"file":"take1.mp4","in":1.2,"out":4.5},{"file":"take2.mov","in":0,"out":2}]
```

Run `node "<skill>/scripts/run.mjs" cut plan.json new.mp4` using this skill's directory. For vertical delivery add `--size 1080x1920`. Default is 1920x1080. Keeps the full frame with padding, uses 30 fps SDR H.264, first video and first audio, and adds silence to silent shots. MP4 output must be new. Suitable for short rough cuts with up to 32 shots and source tracks starting together. The helper validates timing and decodes the render. Inspect image and sound separately. Keep the edit list with the result. For different framing, color, frame rate, mixing or longer work use the appropriate editor.
