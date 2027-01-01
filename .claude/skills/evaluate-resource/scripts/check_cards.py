"""Mechanical checks on the cards of docs/research.md and on the links of every text of the repository.

Run it from the root of the repository. Python 3.9 or later and Git, nothing else:

    python .claude/skills/evaluate-resource/scripts/check_cards.py            everything
    python .claude/skills/evaluate-resource/scripts/check_cards.py unslop     only the cards that match

It reads and prints. It changes no file, and runs nothing from the repositories it looks at.
It ends with an error if a link is broken or if a protocol installs a commit that no card reviewed.
"""

import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

RESEARCH = Path("docs/research.md")
OWN = "https://github.com/davillar-ucm/universal-ai-development-kit/blob/main/"
MAX_AGE_DAYS = 90
LICENSE_NAMES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
AGENT = {"User-Agent": "Mozilla/5.0 (compatible; link check)"}

URL = re.compile(r"https?://[^\s)<>`\"']+")
REPO = re.compile(r"https://github\.com/([\w.-]+/[\w.-]+)")
CARD_COMMIT = re.compile(r"commit `([0-9a-f]{7,40})`")
PINNED = re.compile(r"\b([\w-]+/[\w.-]+)[#@]([0-9a-f]{40})\b")
REVIEWED = re.compile(r"[Rr]eviewed on (\d{4}-\d{2}-\d{2})")
FENCE = re.compile(r"(?ms)^ *(`{3,}).*?^ *\1 *$")
HEADING = re.compile(r"(?m)^#{1,6} +(.+?) *$")
TARGET = re.compile(r"\]\(([^)\s]+)\)")


def fetch(url, limit=200_000):
    """Return (status, text). The status is 0 when nobody answered."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=15) as answer:
            return answer.status, answer.read(limit).decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, ""
    except (OSError, ValueError):
        return 0, ""


def cards(text):
    """Yield (name, repository, commit) for each card whose source is a repository at a commit."""
    for section in re.split(r"(?m)^### ", text)[1:]:
        name = section.splitlines()[0].strip()
        source = next((line for line in section.splitlines() if line.startswith("- **Source")), "")
        repo, commit = REPO.search(source), CARD_COMMIT.search(source)
        if repo and commit:
            yield name, repo.group(1), commit.group(1)


def texts():
    """Every Markdown file that is in Git or could be added to it. Ignored files stay out."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "*.md"],
        capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    paths = [Path(name) for name in sorted(filter(None, listed.split("\0")))]
    return {path: path.read_text(encoding="utf-8") for path in paths if path.exists()}


def anchors(text):
    """The names that GitHub gives to the headings of a file."""
    seen = {}
    for heading in HEADING.findall(FENCE.sub("", text)):
        plain = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
        name = re.sub(r"[^\w\- ]", "", plain.lower()).replace(" ", "-")
        seen[name] = seen.get(name, -1) + 1
        yield f"{name}-{seen[name]}" if seen[name] else name


def own_links(files):
    """Yield (link, file) for each link to this repository whose file or heading does not exist."""
    for path, content in files.items():
        for link in TARGET.findall(FENCE.sub("", content)):
            inside = link.startswith(OWN)
            if re.match(r"[a-z]+:", link) and not inside:
                continue
            name, _, anchor = (link[len(OWN):] if inside else link).partition("#")
            target = Path(name) if inside else path.parent / name if name else path
            if not target.exists():
                yield link, path.as_posix()
            elif anchor and target.suffix == ".md" and anchor not in anchors(target.read_text(encoding="utf-8")):
                yield link, path.as_posix()


def license_text(repo, ref):
    for name in LICENSE_NAMES:
        status, text = fetch(f"https://raw.githubusercontent.com/{repo}/{ref}/{name}")
        if status == 200:
            return re.sub(r"\s+", " ", text).strip()
        if status != 404:
            return None
    return ""


def check_card(card):
    name, repo, commit = card
    try:
        done = subprocess.run(
            ["git", "-c", "credential.helper=", "ls-remote", f"https://github.com/{repo}", "HEAD"],
            capture_output=True, text=True, timeout=25, stdin=subprocess.DEVNULL,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
    except subprocess.TimeoutExpired:
        return name, repo, commit, "no answer", ""
    if done.returncode or not done.stdout:
        return name, repo, commit, "NOT FOUND", ""
    head = done.stdout.split()[0]
    if head.startswith(commit):
        return name, repo, commit, "same commit", ""
    before, now = license_text(repo, commit), license_text(repo, head)
    if before is None or now is None:
        state = "license not checked"
    elif not before and not now:
        state = "no license file"
    else:
        state = "same license" if before == now else "LICENSE CHANGED"
    return name, repo, commit, f"moved to {head[:7]}", state


def check_link(url):
    status, _ = fetch(url, limit=1)
    return url, status


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if not RESEARCH.exists():
        sys.exit("Run this from the root of the repository: docs/research.md is not here.")
    only = " ".join(sys.argv[1:]).lower()
    text = RESEARCH.read_text(encoding="utf-8")
    files = texts()

    everything = list(cards(text))
    chosen = [card for card in everything if only in f"{card[0]} {card[1]}".lower()]
    if only and not chosen:
        sys.exit(f"No card with a commit matches '{only}'.")

    where = {}
    if not only:
        for path, content in files.items():
            for url in URL.findall(content):
                if url.startswith(OWN) or re.match(r"https?://(localhost|127\.0\.0\.1)", url):
                    continue
                where.setdefault(url.split("#")[0].rstrip(".,;:"), path.as_posix())

    with ThreadPoolExecutor(8) as repos, ThreadPoolExecutor(16) as web:
        card_results = repos.map(check_card, chosen)
        link_results = web.map(check_link, sorted(where))
        card_results, link_results = list(card_results), list(link_results)

    print(f"## Cards: {len(card_results)}\n")
    for name, repo, commit, state, license_state in card_results:
        print(f"- {name} ({repo}, {commit}): {state}{', ' + license_state if license_state else ''}")
    if only:
        return 0

    reviewed = {repo.lower(): commit for _, repo, commit in everything}
    wrong = []
    for path, content in files.items():
        for repo, commit in PINNED.findall(content):
            if path != RESEARCH and not commit.startswith(reviewed.get(repo.lower(), "none")):
                wrong.append(f"- {path.as_posix()}: {repo} at {commit[:7]}, card at {reviewed.get(repo.lower(), 'no commit')}")
    print(f"\n## Installed commits that no card reviewed: {len(wrong)}\n")
    print("\n".join(sorted(set(wrong))) or "None.")

    lost = list(own_links(files))
    print(f"\n## Links to this repository that lead nowhere: {len(lost)}\n")
    print("\n".join(f"- {link} ({path})" for link, path in lost) or "None.")

    broken = [(url, status) for url, status in link_results if status in (404, 410)]
    unknown = [(url, status) for url, status in link_results if status not in (404, 410) and not 200 <= status < 400]
    print(f"\n## Broken links: {len(broken)} of {len(link_results)}\n")
    print("\n".join(f"- {status} {url} ({where[url]})" for url, status in broken) or "None.")
    print(f"\n## Links that could not be checked: {len(unknown)}\n")
    print("\n".join(f"- {status or 'no answer'} {url} ({where[url]})" for url, status in unknown) or "None.")

    old = []
    for path, content in files.items():
        for found in REVIEWED.findall(content):
            age = (date.today() - date.fromisoformat(found)).days
            if age > MAX_AGE_DAYS:
                old.append(f"- {path.as_posix()}: {found}, {age} days ago")
    print(f"\n## Reviewed more than {MAX_AGE_DAYS} days ago: {len(old)}\n")
    print("\n".join(old) or "None.")
    return 1 if broken or lost or wrong else 0


if __name__ == "__main__":
    sys.exit(main())
