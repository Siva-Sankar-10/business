# Setup checklist

## Phase 0 — repository and access
- [x] Repository created and accessible through GitHub integration.
- [ ] Confirm whether repository should remain public or be changed to private. It is currently public.
- [ ] Protect the default branch and require checks before merging.
- [ ] Add CI for linting, tests and dependency/security scanning.

## Phase 1 — backend and storage
- [ ] Confirm existing Supabase project and region.
- [ ] Create minimal metadata schema with RLS enabled on exposed tables.
- [ ] Choose temporary object storage and lifecycle policy.
- [ ] Configure a secret manager; do not place real secrets in GitHub.

## Phase 2 — cloud execution
- [ ] Choose a cloud container/worker host suitable for FFmpeg and scheduled jobs.
- [ ] Configure daily scheduler in Asia/Kolkata.
- [ ] Configure logs, retries, health checks and spend alerts.
- [ ] Verify actual free-tier limits before enabling workloads.

## Phase 3 — AI providers
- [ ] Choose trend research sources and check their terms/rate limits.
- [ ] Choose script model.
- [ ] Choose video/image generation provider.
- [ ] Choose text-to-speech provider.
- [ ] Confirm licensing, commercial-use rights, watermarks, quotas and pricing.
- [ ] Keep paid API calls disabled until explicitly approved.

## Phase 4 — publishing
- [ ] Confirm Instagram is an eligible Professional account and configure the supported Meta publishing permissions.
- [ ] Configure YouTube Data API OAuth and upload permissions.
- [ ] Test uploads as private/unlisted before any public post.
- [ ] Require owner approval for every video.

## Phase 5 — dashboard and operations
- [ ] Build authenticated preview and approve/reject screen.
- [ ] Show per-platform publishing status.
- [ ] Show analytics with data source and retrieval timestamp.
- [ ] Show verified revenue separately from estimates.
- [ ] Show provider costs and remaining quotas.
- [ ] Test partial failure: one platform succeeds, the other fails.
- [ ] Test 24-hour cleanup only after both platforms succeed.
