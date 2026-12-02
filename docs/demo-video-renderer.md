# Free demo video renderer

This is the first runnable media-generation step in the repository. It creates an original Telugu 9:16 motion-graphics demo with Telugu voice narration using Pillow, FFmpeg and eSpeak/eSpeak-NG.

## Run locally

Install Python 3, Pillow, FFmpeg, Noto Telugu fonts and eSpeak-NG with Telugu voice data, then run:

```bash
python -m pip install Pillow
python scripts/render_demo.py
```

Output: `output/business-automation-demo.mp4`.

## Run in GitHub Actions

Open **Actions → Render free Telugu demo video → Run workflow**. The workflow uses GitHub's Ubuntu runner and uploads an MP4 artifact named `business-telugu-demo-video` for seven days.

## Important scope

- This is a deterministic, original motion-graphics demo—not an AI-generated cinematic video.
- It does not need a GPU, API key, Supabase project, paid credit or external AI provider.
- It proves that the repository can render and package a vertical video in a free GitHub Actions run.
- It is not yet connected to the daily Supabase queue, trend research, approval dashboard, Instagram or YouTube publishing.
- The video must be reviewed by the owner before any future publishing integration.
