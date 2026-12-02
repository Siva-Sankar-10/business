# Enable the daily queue automation

The first automation milestone is implemented: GitHub Actions runs daily at 09:00 Asia/Kolkata and inserts one durable, idempotent job per local calendar date into Supabase. It does not generate or publish a video yet.

## 1. Create the queue table

In the Supabase project SQL Editor, run:
`supabase/migrations/202612020001_video_jobs.sql`

## 2. Add GitHub Actions secrets

In the repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:

- `SUPABASE_URL`: Project URL.
- `SUPABASE_SERVICE_ROLE_KEY`: service-role key. Keep it secret; never put it in source code, notebook output, or client-side code.

## 3. Run a safe test

Open **Actions → Daily video queue → Run workflow**. The run should finish successfully. In Supabase Table Editor, confirm that `video_jobs` contains today's date with status `queued`. Running it again on the same date must not create a duplicate.

If secrets are missing, the run fails with `SETUP_REQUIRED` and creates no job. No paid service is called.

## Current boundary

This milestone provides a scheduled, persistent queue entry only. Trend research, script generation, cloud-GPU rendering, review UI, and platform publishing are not yet implemented. They will be added as separate workers. The queue must remain paused whenever free compute is unavailable; never add paid fallback. Human approval remains mandatory before either platform is published to.
