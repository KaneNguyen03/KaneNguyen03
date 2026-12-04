import json
import os
import time
from collections import Counter
from http.client import IncompleteRead
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

OUT = Path(__file__).resolve().parents[1] / "stats.json"
LOGIN = "KaneNguyen03"
QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      startedAt endedAt
      totalCommitContributions totalPullRequestContributions
      totalPullRequestReviewContributions restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount contributionLevel } }
      }
      commitContributionsByRepository(maxRepositories: 100) {
        repository {
          isPrivate
          languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
            totalSize edges { size node { name } }
          }
        }
        contributions { totalCount }
      }
    }
  }
}
"""
LEVELS = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}


def query(token):
    body = json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode()
    request = Request("https://api.github.com/graphql", body, {"Authorization": f"Bearer {token}"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=60) as response:
                data = json.load(response)
            break
        except (OSError, IncompleteRead):
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))
    if data.get("errors") or not (data.get("data") or {}).get("user"):
        raise RuntimeError(f"GitHub GraphQL error: {data.get('errors')}")
    return data["data"]["user"]["contributionsCollection"]


def streaks(days):
    longest = run = 0
    for day in days:
        run = run + 1 if day["count"] else 0
        longest = max(longest, run)
    current = 0
    for i, day in enumerate(reversed(days)):
        if day["count"]:
            current += 1
        elif i:
            break
    return current, longest


def summarize(c):
    days = [
        {"date": d["date"], "count": d["contributionCount"], "level": LEVELS[d["contributionLevel"]]}
        for w in c["contributionCalendar"]["weeks"] for d in w["contributionDays"]
    ]
    weights = Counter()
    for repo in c["commitContributionsByRepository"]:
        langs = repo["repository"]["languages"]
        for edge in langs["edges"]:
            weights[edge["node"]["name"]] += repo["contributions"]["totalCount"] * edge["size"] / langs["totalSize"]
    total_weight = sum(weights.values()) or 1
    months = Counter()
    for d in days:
        months[d["date"][:7]] += d["count"]
    current, longest = streaks(days)
    stats = {
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "from": c["startedAt"][:10],
        "to": c["endedAt"][:10],
        "private_visible": any(r["repository"]["isPrivate"] for r in c["commitContributionsByRepository"]),
        "contributions": c["contributionCalendar"]["totalContributions"],
        "commits": c["totalCommitContributions"],
        "pull_requests": c["totalPullRequestContributions"],
        "reviews": c["totalPullRequestReviewContributions"],
        "private_hidden": c["restrictedContributionsCount"],
        "streak": current,
        "longest_streak": longest,
        "busiest_month": list(max(months.items(), key=lambda kv: kv[1])),
        "languages": [[name, round(100 * w / total_weight, 1)] for name, w in weights.most_common(6)],
        "days": days,
    }
    assert sum(d["count"] for d in days) == stats["contributions"], "calendar does not add up"
    return stats


def main():
    personal = os.environ.get("PROFILE_STATS_TOKEN")
    stats = None
    if personal:
        try:
            stats = summarize(query(personal))
        except Exception as error:
            print(f"PROFILE_STATS_TOKEN did not work ({error.__class__.__name__}); falling back to GITHUB_TOKEN")
    if stats is None:
        stats = summarize(query(os.environ["GITHUB_TOKEN"]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(stats, separators=(",", ":")) + "\n", encoding="utf-8")
    tmp.replace(OUT)
    print(f"{stats['contributions']} contributions, private visible: {stats['private_visible']}")


if __name__ == "__main__":
    assert streaks([{"count": c} for c in [1, 1, 0, 1, 1, 1, 0]]) == (3, 3)
    assert streaks([{"count": c} for c in [1, 1, 1, 0, 1, 0, 0]]) == (0, 3)
    assert streaks([{"count": c} for c in [1, 0, 1, 1]]) == (2, 2)
    sample = {
        "startedAt": "2026-01-01T00:00:00Z", "endedAt": "2026-01-01T23:59:59Z",
        "totalCommitContributions": 1, "totalPullRequestContributions": 0,
        "totalPullRequestReviewContributions": 0, "restrictedContributionsCount": 0,
        "contributionCalendar": {"totalContributions": 1, "weeks": [{"contributionDays": [
            {"date": "2026-01-01", "contributionCount": 1, "contributionLevel": "FIRST_QUARTILE"}]}]},
        "commitContributionsByRepository": [{"repository": {"isPrivate": False, "languages": {
            "totalSize": 0, "edges": []}}, "contributions": {"totalCount": 1}}],
    }
    assert summarize(sample)["private_visible"] is False
    sample["commitContributionsByRepository"][0]["repository"]["isPrivate"] = True
    assert summarize(sample)["private_visible"] is True
    main()
