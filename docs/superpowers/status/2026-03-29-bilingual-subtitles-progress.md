# Bilingual Subtitles Progress Checkpoint

## Current State

- Source video: `D:\workspace\translate\NPJS-090.mp4`
- Generated subtitle: `D:\workspace\translate\output\NPJS-090\NPJS-090.bilingual.srt`
- Manifest: `D:\workspace\translate\output\NPJS-090\manifest.json`
- Original segments: `D:\workspace\translate\output\NPJS-090\segments.original.json`
- Translated segments: `D:\workspace\translate\output\NPJS-090\segments.translated.json`

## What Is Done

- Built a local subtitle pipeline in `subtitle_agent/`
- Added tests for skip logic, SRT rendering, and translation batching
- Installed local runtime dependencies
- Ran the pipeline once against `NPJS-090.mp4`
- Moved raw media to `D:\workspace\translate-media\raw`
- Moved generated outputs to `D:\workspace\translate-media\generated`
- Reserved repository contents for source code, tests, and documentation only

## What To Check Next

- Review subtitle quality from the generated `.srt`
- If recognition quality is poor, retry with a different transcription model or backend
- Re-run the CLI after adjustments; completed jobs should skip when manifest matches

## Resume Command

```powershell
$env:DEEPSEEK_API_KEY='<set-on-resume>'
& 'C:\Users\45982\AppData\Local\Programs\Python\Python311\python.exe' -m subtitle_agent.cli --input 'D:\workspace\translate\NPJS-090.mp4' --output-root 'D:\workspace\translate\output' --model small --device cpu --compute-type int8 --parallelism 6
```
