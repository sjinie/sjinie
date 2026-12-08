"""Write recent public GitHub activity (commits, PRs, releases, new repos) into README.md.

The public Events API no longer carries commit lists or PR titles in its payloads,
so this script looks those up with one extra request per shown item.
Only the standard library is used, so the workflow needs no install step.
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

USER = os.environ.get("GH_USERNAME", "sjinie")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
MAX_LINES = int(os.environ.get("MAX_LINES", "8"))
EXCLUDE = {r.strip() for r in os.environ.get("EXCLUDE_REPOS", "").split(",") if r.strip()}
README = os.environ.get("TARGET_FILE", "README.md")
START, END = "<!--START_SECTION:activity-->", "<!--END_SECTION:activity-->"
KST = timezone(timedelta(hours=9))
API = "https://api.github.com"


def get(path):
    req = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        print(f"warn: GET {path} -> {e.code}", file=sys.stderr)
        return None


def md_escape(text):
    return re.sub(r"([\[\]|`*_<>])", r"\\\1", text.splitlines()[0].strip())[:80]


_default_branch = {}


def default_branch(repo):
    if repo not in _default_branch:
        info = get(f"/repos/{repo}") or {}
        _default_branch[repo] = info.get("default_branch")
    return _default_branch[repo]


def push_line(repo, pushes):
    """pushes: PushEvent payloads for one repo on one day, newest first."""
    total, latest, fallback = 0, None, None
    for p in pushes:
        before, head = p.get("before", ""), p.get("head", "")
        commits = []
        if before and set(before) != {"0"}:
            cmp_ = get(f"/repos/{repo}/compare/{before}...{head}")
            if cmp_:
                total += cmp_.get("total_commits", 0)
                commits = cmp_.get("commits") or []
        if not commits:
            commit = get(f"/repos/{repo}/commits/{head}")
            if commit:
                total += 1
                commits = [commit]
        fallback = fallback or (commits[-1] if commits else None)
        # Merge commits only repeat a PR title, so show the newest real commit instead.
        for c in reversed(commits):
            if not latest and not c["commit"]["message"].startswith(("Merge pull request", "Merge branch")):
                latest = c
    latest = latest or fallback
    if not latest:
        return None
    msg = md_escape(latest["commit"]["message"])
    return f"커밋 {total}건: [{msg}]({latest['html_url']})"


def pr_line(repo, payload):
    number = payload.get("number") or payload.get("pull_request", {}).get("number")
    pr = get(f"/repos/{repo}/pulls/{number}")
    if not pr:
        return None
    if pr.get("merged_at"):
        verb = "PR 병합"
    elif pr.get("state") == "open":
        verb = "PR 진행 중"
    else:
        return None  # closed without merge
    return f"{verb} #{number}: [{md_escape(pr['title'])}]({pr['html_url']})"


def build_lines():
    events = get(f"/users/{USER}/events/public?per_page=100") or []
    lines, seen_pr, push_groups = [], set(), {}

    # Group default-branch pushes by (repo, KST day) so one busy day is one line.
    for ev in events:
        if ev["type"] == "PushEvent" and ev["repo"]["name"] not in EXCLUDE:
            repo = ev["repo"]["name"]
            day = datetime.fromisoformat(ev["created_at"].replace("Z", "+00:00")).astimezone(KST).date()
            push_groups.setdefault((repo, day), []).append(ev)

    emitted_push = set()
    for ev in events:
        if len(lines) >= MAX_LINES:
            break
        repo = ev["repo"]["name"]
        if repo in EXCLUDE:
            continue
        when = datetime.fromisoformat(ev["created_at"].replace("Z", "+00:00")).astimezone(KST)
        text = None
        if ev["type"] == "PushEvent":
            key = (repo, when.date())
            if key in emitted_push:
                continue
            emitted_push.add(key)
            branch = default_branch(repo)
            pushes = [e["payload"] for e in push_groups[key]
                      if not branch or e["payload"].get("ref") == f"refs/heads/{branch}"]
            text = push_line(repo, pushes) if pushes else None
        elif ev["type"] == "PullRequestEvent":
            # Newest event per PR wins, so a merged PR is not listed twice.
            key = (repo, ev["payload"].get("number"))
            if key in seen_pr:
                continue
            text = pr_line(repo, ev["payload"])
            if text:
                seen_pr.add(key)
        elif ev["type"] == "ReleaseEvent" and ev["payload"].get("action") == "published":
            rel = ev["payload"]["release"]
            text = f"릴리스: [{md_escape(rel.get('name') or rel['tag_name'])}]({rel['html_url']})"
        elif ev["type"] == "CreateEvent" and ev["payload"].get("ref_type") == "repository":
            text = "새 저장소"
        if text:
            short = repo.split("/", 1)[1] if repo.startswith(f"{USER}/") else repo
            lines.append((when, f"- `{when:%m.%d}` [{short}](https://github.com/{repo}) {text}"))
    return [line for _, line in sorted(lines, key=lambda x: x[0], reverse=True)]


def main():
    with open(README, encoding="utf-8") as f:
        readme = f.read()
    if START not in readme or END not in readme:
        sys.exit(f"{README} has no {START} ... {END} markers")
    lines = build_lines()
    if not lines:
        print("no activity found; README left unchanged")
        return
    body = "\n".join(lines)
    new = re.sub(re.escape(START) + r".*?" + re.escape(END),
                 lambda _: f"{START}\n{body}\n{END}", readme, flags=re.S)
    if new != readme:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"updated {len(lines)} lines")
    else:
        print("no change")


if __name__ == "__main__":
    main()
