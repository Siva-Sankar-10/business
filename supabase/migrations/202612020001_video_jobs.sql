-- Minimal durable queue for the daily short-video workflow.
-- Run in the Supabase SQL editor. The service-role key is server-side only.

create extension if not exists pgcrypto;

create table if not exists public.video_jobs (
    id uuid primary key default gen_random_uuid(),
    scheduled_date date not null unique,
    status text not null default 'queued'
        check (status in (
            'queued', 'researching', 'scripting', 'awaiting_free_gpu',
            'generating', 'quality_check', 'awaiting_approval',
            'approved', 'rejected', 'publishing', 'published',
            'instagram_failed', 'youtube_failed', 'generation_failed',
            'cleanup_pending', 'cleaned'
        )),
    stage text not null default 'trend_research',
    attempts integer not null default 0 check (attempts >= 0),
    next_run_at timestamptz not null default now(),
    metadata jsonb not null default '{}'::jsonb,
    created_at timestamptz not null default now(),
    updated_at timestamptz not null default now()
);

create index if not exists video_jobs_due_idx
    on public.video_jobs (status, next_run_at);

alter table public.video_jobs enable row level security;

-- No anon/authenticated write policy is created. Only trusted server-side
-- service-role workers can enqueue or mutate jobs. Never expose that key.
