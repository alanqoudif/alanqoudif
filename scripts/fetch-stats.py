"""Fetch live GitHub profile numbers into assets/stats.json for the stats card.

Usage: python3 scripts/fetch-stats.py [assets-dir]
Token: GITHUB_TOKEN env var, else `gh auth token`. Contribution totals include
private contributions only when the token belongs to the profile owner.
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

USER = "alanqoudif"
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "assets") / "stats.json"

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, privacy: PUBLIC) { totalCount }
    pullRequests(states: MERGED) { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
  }
}
"""


def token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def graphql():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {token()}", "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]["user"]


def achievements(previous):
    """Achievements have no API; read them from the public profile page."""
    try:
        req = urllib.request.Request(f"https://github.com/{USER}", headers={"User-Agent": "profile-stats"})
        html = urllib.request.urlopen(req, timeout=30).read().decode()
    except OSError:
        return previous
    block = html.split('class="d-flex flex-wrap">', 1)[-1].split("</div>", 1)[0]
    found = []
    for m in re.finditer(r'alt="Achievement: ([^"]+)"[^>]*/>(?:<span[^>]*>x(\d+)</span>)?', block):
        found.append({"name": m.group(1), "tier": int(m.group(2) or 1)})
    return found or previous


def streaks(days):
    longest = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] > 0 else 0
        longest = max(longest, cur)
    current = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"] > 0:
            current += 1
        elif i > 0:  # today may still be empty
            break
    return current, longest


u = graphql()
cal = u["contributionsCollection"]["contributionCalendar"]
days = [d for w in cal["weeks"] for d in w["contributionDays"]]
current, longest = streaks(days)
prev = json.loads(OUT.read_text()) if OUT.exists() else {}
data = {
    "updated": dt.date.today().isoformat(),
    "contributions": cal["totalContributions"],
    "active_days": sum(1 for d in days if d["contributionCount"] > 0),
    "current_streak": current,
    "longest_streak": longest,
    "merged_prs": u["pullRequests"]["totalCount"],
    "public_repos": u["repositories"]["totalCount"],
    "followers": u["followers"]["totalCount"],
    "since": u["createdAt"][:4],
    "weekly": [sum(d["contributionCount"] for d in w["contributionDays"]) for w in cal["weeks"]],
    "achievements": achievements(prev.get("achievements", [])),
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(data, indent=2) + "\n")
print({k: v for k, v in data.items() if k != "weekly"})
