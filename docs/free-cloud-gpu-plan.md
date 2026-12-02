# Free cloud GPU plan (laptop GPU not required)

## Non-negotiable budget rule

This project must remain at **$0 unless the owner explicitly approves a paid service**. Do not add billing details, enable paid APIs, start paid compute, buy credits, or automatically fall back to a paid provider. If a free quota is unavailable, pause the job and report that it is waiting for free capacity.

## Execution model

The owner's laptop GPU is not part of the production path. Video generation and rendering run in a hosted notebook/worker with an available free GPU. The laptop is only needed to open the notebook/dashboard and review the preview; it can use CPU-only hardware.

## First target: Kaggle Notebooks (manual pilot)

1. Create/sign in to a Kaggle account and verify notebook access.
2. Import this repository's notebook once the generation notebook is added.
3. In notebook settings, select an available free GPU accelerator. Availability and quotas are controlled by Kaggle and are not guaranteed.
4. Run a preflight cell that reports GPU model, VRAM, disk, internet access and remaining session constraints.
5. Only download model weights after the preflight passes. Use a model/checkpoint whose license permits the intended use.
6. Generate one short, low-resolution test clip first. Do not assume a free T4/P100 session can run every video model; large models may exceed VRAM or session limits.
7. Assemble narration, captions and final 9:16 video with free open-source tools such as FFmpeg.
8. Export the preview for owner review. Publishing remains disabled until a separate approved publishing integration is configured.

## Fallback behavior

- If no free GPU is offered, leave the job queued and stop. Never switch to paid compute.
- If the selected model does not fit the available GPU, stop and report the measured GPU/VRAM; do not silently select a paid endpoint.
- If a notebook session is interrupted, save only resumable metadata/checkpoints where permitted and retry in a later free session.
- Do not promise 30 completed videos/month: free GPU availability, session quotas, model runtime and storage limits vary.

## What remains outside the notebook

Kaggle free notebooks are suitable for a manually started pilot, not a guaranteed always-on scheduler or production publishing server. A dependable daily scheduler, private persistent storage, social OAuth and unattended uploads may require separate services. Keep those components off until a verified $0 option is available and explicitly configured. Do not place social tokens in notebook output or repository files.

## Approval and cleanup safeguards

- Every finished video must be previewed and explicitly approved by the owner before upload.
- Track Instagram and YouTube success independently.
- Retain the rendered file for 24 hours after both uploads are confirmed; only then delete temporary binaries.
- Never delete the only recovery copy while either platform is pending or failed.
- Store only required metadata/analytics/verified revenue records long-term. Clearly label estimated revenue as estimates.

## References

- Kaggle Notebooks: https://www.kaggle.com/docs/notebooks
- Wan video models: https://github.com/Wan-Video/Wan2.2
- FFmpeg: https://ffmpeg.org/
- Google Colab FAQ (alternative free sessions; quotas and availability vary): https://research.google.com/colaboratory/faq.html
