#!/usr/bin/env python3
"""Work Wrapped: count your own Git year locally (no AI, no tokens, nothing is sent anywhere).

Usage:
    python git_stats.py                      # the repo you are in
    python git_stats.py ~/code               # every repo directly inside ~/code (and ~/code itself if it is one)
    python git_stats.py repoA repoB --since 2026-01-01 --author you@company.com

Prints one JSON object. Paste it into the Work Wrapped page together with Claude's answer.
Counts your commits (no merges), Friday commits after 18:00 (commit's own time zone), your favourite commit message word
and the lines you deleted. Your author is the user.email of each repo unless --author is given.
Python 3.8+, standard library only.
"""
import argparse
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

STOP = set("""a an and the to of in on for with from by at as is be it this that into out up off via vs
fixes fixed add adds added update updates updated wip merge branch pr""".split())


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout if r.returncode == 0 else ""


def repos_in(path):
    p = Path(path).expanduser().resolve()
    if (p / ".git").exists():
        yield p
    if p.is_dir():
        for child in sorted(p.iterdir()):
            if child.is_dir() and (child / ".git").exists():
                yield child


def main():
    ap = argparse.ArgumentParser(description="Count your own Git year for Work Wrapped.")
    ap.add_argument("paths", nargs="*", default=["."])
    ap.add_argument("--since", default="2026-01-01")
    ap.add_argument("--author", help="your commit e-mail (default: user.email of each repo)")
    a = ap.parse_args()

    seen, commits, friday, deleted = set(), 0, 0, 0
    words = Counter()
    for path in a.paths:
        for repo in repos_in(path):
            if repo in seen:
                continue
            seen.add(repo)
            author = a.author or git(repo, "config", "user.email").strip()
            if not author:
                continue
            out = git(repo, "log", "--all", "--no-merges", f"--since={a.since}", f"--author={author}",
                      "--date=format:%u %H", "--pretty=format:\x1e%H\x1f%ad\x1f%s", "--numstat")
            for block in out.split("\x1e")[1:]:
                head, _, stats = block.partition("\n")
                parts = head.split("\x1f")
                if len(parts) < 3:
                    continue
                commits += 1
                day, hour = (parts[1].split() + ["", "0"])[:2]
                if day == "5" and hour.isdigit() and int(hour) >= 18:
                    friday += 1
                for w in re.findall(r"[a-zA-Z][a-zA-Z'-]{2,}", parts[2].lower()):
                    if w not in STOP:
                        words[w] += 1
                for line in stats.splitlines():
                    cols = line.split("\t")
                    if len(cols) == 3 and cols[1].isdigit():
                        deleted += int(cols[1])
    if not seen:
        sys.exit("No Git repositories found. Run it inside a repo or give a folder that contains repos.")
    word = words.most_common(1)[0][0] if words else None
    print(json.dumps({"commits": commits, "friday_commits": friday, "commit_word": word, "lines_deleted": deleted,
                      "repos_counted": len(seen)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
