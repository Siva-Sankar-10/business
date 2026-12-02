# Architecture

## Daily pipeline

1. Scheduler starts one daily run (Asia/Kolkata).
2. Trend research collects permitted public signals and records source URLs and timestamps.
3. Topic selector chooses a topic suitable for an original, fact-checked short video.
4. Script agent drafts narration, scene plan, captions and platform metadata.
5. Media worker generates/assembles visuals, voiceover, captions and a vertical 9:16 render.
6. QA checks duration, dimensions, audio presence, subtitle timing, black frames, file integrity, factual claims and rights/provenance notes.
7. Dashboard presents the finished preview. Status becomes `awaiting_approval`.
8. Owner approves or rejects. No automatic publishing before explicit approval.
9. Publisher uploads to each connected platform and records each platform's independent result and media ID/URL.
10. Cleanup starts only after both required platforms report successful publication. Keep a 24-hour recovery window, then delete temporary media. If either upload fails or is pending, retain the media and retry safely.

## Suggested states

`queued -> researching -> scripting -> generating -> quality_check -> awaiting_approval -> approved -> publishing -> published -> cleanup_pending -> cleaned`

Failure states: `generation_failed`, `qa_failed`, `rejected`, `instagram_failed`, `youtube_failed`. Failures must retain diagnostic metadata and any media needed for retry.

## Data minimization

Persist metadata, not permanent video binaries:
- video/job ID, topic, script version and provenance
- approval actor/time and approval decision
- per-platform publish status, platform media ID, URL and timestamps
- analytics snapshots with retrieval timestamps
- verified revenue records and provider/source
- provider usage and cost records

Do not infer revenue from views, likes or engagement. Display estimated earnings separately and only when explicitly labelled as estimates.

## Security

- Private secrets only in a cloud secret manager or protected deployment environment.
- Never commit API keys, OAuth tokens, service-role keys or passwords.
- Use least-privilege OAuth scopes and short-lived credentials where supported.
- Enable row-level security for exposed Supabase tables; keep service-role credentials server-side only.
- Require authenticated owner access for approval actions.
- Verify webhook signatures and make publishing/cleanup jobs idempotent.
- Set hard spending limits/alerts where providers support them; paid actions remain disabled until owner approval.
- Use protected branches, CI tests and rollback to the last known-good deployment.

## Content and platform compliance

Use trends as inspiration, not as permission to reproduce someone else's content. Use original scripts and properly licensed/generated assets and music. Respect each platform's current API eligibility, publishing limits, disclosure rules and monetization policies.
