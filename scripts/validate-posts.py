#!/usr/bin/env python3
"""Validate Smart Kurashi article files before commit/push.

Blocks the exact failure classes that froze the site in Nov-Dec 2026:
  1. frontmatter that does not parse as YAML
  2. `tags` stored as a string instead of a list
  3. `<` immediately followed by a non-ASCII char in the body (MDX breakage)
  4. missing/empty title or date

Usage:
  validate-posts.py --all        validate every file under content/
  validate-posts.py --staged     validate staged content files only
  validate-posts.py FILE ...     validate the given files
Exit 0 = all good, 1 = violations found (listed on stdout).
"""
import os
import re
import subprocess
import sys

try:
    import yaml
except ImportError:
    print("PyYAML missing; cannot validate.")
    sys.exit(1)

REPO = os.path.expanduser("~/smart-kurashi")
LT_PAT = re.compile(r"<(?=[^\x00-\x7f])")


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text
    end = text.find("\n---", 3)
    if end < 0:
        return None, text
    return text[3:end], text[end + 4:]


def check_file(path):
    problems = []
    text = open(path, encoding="utf-8", errors="replace").read()
    fm, body = split_frontmatter(text)
    if fm is None:
        return ["no frontmatter block"]
    try:
        data = yaml.safe_load(fm)
    except Exception as exc:
        return [f"frontmatter YAML parse error: {exc}"]
    if not isinstance(data, dict):
        return ["frontmatter is not a mapping"]
    if "tags" in data and not isinstance(data["tags"], list):
        problems.append("tags is not a list")
    title = data.get("title")
    if not (isinstance(title, str) and title.strip()):
        problems.append("missing or empty title")
    if not data.get("date"):
        problems.append("missing date")
    # GEO completeness is mandatory for new articles (dated on/after
    # 2026-12-06); older articles are grandfathered and backfilled in batches.
    if data.get("date") and str(data.get("date")) >= "2026-12-06":
        desc = data.get("description")
        if not (isinstance(desc, str) and len(desc.strip()) >= 40):
            problems.append("new article needs a description of at least 40 chars (GEO)")
        faq = data.get("faq")
        if not (isinstance(faq, list) and len(faq) >= 2):
            problems.append("new article needs faq with at least 2 Q&A entries (GEO)")
    in_code = False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code and LT_PAT.search(line):
            problems.append("body has '<' followed by non-ASCII char (breaks MDX)")
            break
    return problems


def repo_files():
    out = []
    for root, _dirs, files in os.walk(os.path.join(REPO, "content")):
        for name in files:
            if name.endswith((".md", ".mdx")):
                out.append(os.path.join(root, name))
    return sorted(out)


def staged_files():
    raw = subprocess.run(
        ["git", "-c", "core.quotepath=false", "diff", "--cached", "--name-only", "-z"],
        cwd=REPO, capture_output=True, text=True).stdout
    return [os.path.join(REPO, p) for p in raw.split("\0")
            if p.startswith("content/") and p.endswith((".md", ".mdx"))]


def main():
    args = sys.argv[1:]
    if args and args[0] == "--all":
        files = repo_files()
    elif args and args[0] == "--staged":
        files = staged_files()
    else:
        files = [os.path.abspath(a) for a in args]
    bad = 0
    for path in files:
        if not os.path.exists(path):
            continue
        problems = check_file(path)
        if problems:
            bad += 1
            rel = os.path.relpath(path, REPO)
            for p in problems:
                print(f"INVALID {rel}: {p}")
    if bad:
        print(f"VALIDATION FAILED: {bad} file(s) invalid out of {len(files)} checked.")
        return 1
    print(f"VALIDATION OK: {len(files)} file(s) checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
