# Autonomous AI Media

A cloud-first workflow for producing one original short-form video per day, presenting it for owner approval, then publishing the approved video to Instagram Reels and YouTube Shorts.

## Product rules

- Target: one video per day.
- Human approval is mandatory for every video before publishing.
- Generate original content informed by public trends; do not copy other creators' videos, scripts, footage, or protected music.
- Publish to Instagram and YouTube only after approval and platform-specific checks.
- Keep a small metadata record (script/title, status, platform IDs/URLs, timestamps, analytics and verified revenue).
- Retain the rendered media until both platform uploads are confirmed. Keep a 24-hour recovery window, then delete temporary source/render/audio files automatically.
- Never delete media when either platform upload is pending or failed.
- Never enable paid services, incur charges, or increase quotas without the owner's explicit approval.
- Store credentials only in the deployment platform's secret manager. Never commit secrets.

## Planned architecture

- GitHub: source control and CI.
- Supabase: small relational metadata store and approval state (not long-term video storage).
- Object storage: temporary media staging with lifecycle cleanup.
- Cloud worker/container: scheduled research, rendering and upload jobs.
- AI providers: trend-assisted research, script drafting, image/video generation and text-to-speech.
- Dashboard: preview, approve/reject, publication status, analytics, costs and verified revenue.
- Instagram Graph API / approved publishing integration and YouTube Data API for publishing.

## Status

Initial repository scaffold. No accounts, credentials, cloud resources, scheduled jobs, or social publishing connections have been configured by this repository yet.

See [docs/architecture.md](docs/architecture.md) and [docs/setup-checklist.md](docs/setup-checklist.md).

## Free cloud GPU pilot

The laptop GPU is not required. Start with the [free cloud GPU plan](docs/free-cloud-gpu-plan.md) and run the [Kaggle GPU preflight notebook](notebooks/kaggle_free_gpu_preflight.ipynb). The preflight checks whether a free GPU is actually attached before any model download. Free GPU capacity is not guaranteed; jobs must pause rather than fall back to paid compute.


## Daily queue automation (first working milestone)

A GitHub Actions workflow is now defined to run at 09:00 Asia/Kolkata and enqueue one job per local date in Supabase. It is idempotent and has no paid fallback. Follow [the automation setup guide](docs/automation-setup.md) to create the table and configure the two repository secrets. The workflow cannot create jobs until those user-owned Supabase setup steps are completed.

This is queue automation only—not yet end-to-end video generation or social publishing.

## Free Telugu demo renderer

A manual GitHub Actions workflow now renders an original Telugu 9:16 motion-graphics sample with Telugu narration using Pillow, FFmpeg and eSpeak-NG—no API keys, GPU or paid credits required. See [the demo renderer guide](docs/demo-video-renderer.md). This is a rendering proof-of-concept, not yet an AI video-generation worker and not connected to the daily queue.
