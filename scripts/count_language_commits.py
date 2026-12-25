#!/usr/bin/env python3
"""
Count my commits per language across all my public repositories and write
data/language_commits.json.

A commit counts once for every language it touches, so a commit that changes a
Python file and a TypeScript file counts for both. Merge commits, other
people's commits, and generated or vendored files are left out.

Run daily by .github/workflows/update-profile-art.yml.
"""
import collections
import json
import os
import subprocess
import sys
import tempfile

import requests

USERNAME = os.environ.get("GH_PROFILE_USER", "Zeeshaan-23")
# Matched against commit author names and emails, ignoring case.
AUTHOR = os.environ.get("GH_PROFILE_AUTHOR", "zeeshaan")
OUT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "language_commits.json")

LANGUAGES = {
    ".py": "Python", ".ipynb": "Jupyter Notebook", ".go": "Go",
    ".js": "JavaScript", ".jsx": "JavaScript", ".mjs": "JavaScript", ".cjs": "JavaScript",
    ".ts": "TypeScript", ".tsx": "TypeScript",
    ".html": "HTML", ".ejs": "EJS", ".css": "CSS", ".scss": "CSS",
    ".java": "Java", ".c": "C", ".h": "C", ".cpp": "C++", ".hpp": "C++",
    ".sql": "SQL", ".sh": "Shell", ".ps1": "PowerShell", ".rs": "Rust",
}
SKIP_DIRS = {"node_modules", "vendor", "dist", "build", ".next", "_generated", ".venv", "venv"}


def list_repos():
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    repos, page = [], 1
    while True:
        resp = requests.get(
            f"https://api.github.com/users/{USERNAME}/repos",
            params={"per_page": 100, "page": page}, headers=headers, timeout=30,
        )
        resp.raise_for_status()
        batch = resp.json()
        repos += [r["clone_url"] for r in batch if r["size"] > 0]
        if len(batch) < 100:
            return repos
        page += 1


def language_of(path):
    parts = path.split("/")
    if SKIP_DIRS.intersection(parts[:-1]) or ".min." in parts[-1]:
        return None
    return LANGUAGES.get(os.path.splitext(parts[-1])[1].lower())


def read_commits(repo_path):
    """Yield (sha, languages) for each of my commits on the default branch."""
    log = subprocess.run(
        ["git", "-C", repo_path, "-c", "core.quotePath=false", "log", "HEAD",
         "--no-merges", "--no-renames", "--regexp-ignore-case", f"--author={AUTHOR}",
         "--name-only", "--format=%x00%H"],
        check=True, capture_output=True, text=True, encoding="utf-8", errors="replace",
    ).stdout
    for entry in log.split("\0")[1:]:
        sha, *paths = entry.split("\n")
        yield sha, {lang for lang in map(language_of, filter(None, paths)) if lang}


def main():
    # Local clones can be passed as arguments to run this without the API.
    local = sys.argv[1:]
    commits = {}
    with tempfile.TemporaryDirectory() as tmp:
        paths = local
        if not local:
            paths = []
            for i, url in enumerate(list_repos()):
                path = os.path.join(tmp, str(i))
                # Only the history and file names are needed, not file contents.
                subprocess.run(["git", "clone", "--quiet", "--bare", "--filter=blob:none", url, path],
                               check=True)
                paths.append(path)
        repos_with_commits = 0
        for path in paths:
            mine = dict(read_commits(path))
            repos_with_commits += bool(mine)
            commits.update(mine)  # keyed by sha, so forks don't count twice

    counts = collections.Counter(lang for langs in commits.values() for lang in langs)
    if not counts:
        sys.exit("no commits found -- check GH_PROFILE_AUTHOR")
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    with open(OUT_PATH, "w") as f:
        json.dump({"commits_read": len(commits), "repositories": repos_with_commits,
                   "languages": [{"name": n, "commits": c} for n, c in ranked]}, f, indent=2)
        f.write("\n")
    print(f"{len(commits)} commits, {repos_with_commits} repositories: {ranked}")


if __name__ == "__main__":
    main()
