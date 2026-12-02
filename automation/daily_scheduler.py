"""Create one idempotent daily video job in Supabase.

Requires SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY in the runner environment.
This module only queues work; it never spends money or publishes content.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Kolkata")


def main() -> int:
    base_url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    service_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY", "")
    if not base_url or not service_key:
        print("SETUP_REQUIRED: configure SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY. No job was created.")
        return 2

    today = datetime.now(TZ).date().isoformat()
    payload = [{
        "scheduled_date": today,
        "status": "queued",
        "stage": "trend_research",
        "attempts": 0,
        "metadata": {
            "timezone": "Asia/Kolkata",
            "created_by": "github_actions_daily_scheduler",
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "policy": "free_only_manual_approval_required"
        }
    }]
    url = f"{base_url}/rest/v1/video_jobs?on_conflict=scheduled_date"
    request = Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "apikey": service_key,
            "Authorization": f"Bearer {service_key}",
            "Content-Type": "application/json",
            "Prefer": "resolution=ignore-duplicates,return=representation"
        },
    )
    try:
        with urlopen(request, timeout=30) as response:
            body = response.read().decode("utf-8")
            print(f"Scheduler completed for {today}. Supabase response: {body or 'duplicate already queued'}")
            return 0
    except HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(f"SUPABASE_ERROR: HTTP {exc.code}: {detail}", file=sys.stderr)
        return 1
    except (URLError, TimeoutError) as exc:
        print(f"NETWORK_ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
