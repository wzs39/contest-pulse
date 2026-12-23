#!/usr/bin/env python3
import json
import urllib.request
from datetime import datetime, timezone

API_URL = "https://codeforces.com/api/contest.list?gym=false"

def main():
    req = urllib.request.Request(API_URL, headers={"User-Agent": "ContestPulse-GitHub-Action/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if data.get("status") != "OK":
        raise RuntimeError("Codeforces API returned non-OK status")

    upcoming = [
        c for c in data.get("result", [])
        if c.get("phase") in ("BEFORE", "CODING") and c.get("startTimeSeconds")
    ]
    upcoming.sort(key=lambda c: c["startTimeSeconds"])

    formatted = []
    for c in upcoming[:6]:
        start_ts = c["startTimeSeconds"]
        dur = c.get("durationSeconds", 7200)
        start_iso = datetime.fromtimestamp(start_ts, tz=timezone.utc).isoformat().replace("+00:00", "Z")
        end_iso = datetime.fromtimestamp(start_ts + dur, tz=timezone.utc).isoformat().replace("+00:00", "Z")
        formatted.append({
            "id": f"cf-{c['id']}",
            "name": c["name"],
            "shortName": f"Codeforces #{c['id']}",
            "hebutLevel": "INTL",
            "category": "cs",
            "isLiveApi": True,
            "contestStart": start_iso,
            "contestEnd": end_iso,
            "url": f"https://codeforces.com/contest/{c['id']}",
            "urlLabel": "Codeforces",
            "scheduleText": f"每日自动同步 · 时长 {dur / 3600:.1f} 小时",
            "notes": "由 GitHub Actions 每日自动同步的最新 Codeforces 国际算法周赛。",
            "milestones": [{"label": "Codeforces 开赛", "date": start_iso, "type": "contest"}]
        })

    out = {
        "updatedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "contests": formatted
    }
    with open("live_cf.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"Updated live_cf.json with {len(formatted)} contests.")

if __name__ == "__main__":
    main()
