#!/usr/bin/env python3
"""Generate a self-hosted SVG snapshot from public GitHub repositories."""

from __future__ import annotations

import html
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

USERNAME = "mananmodi1487"
API_URL = f"https://api.github.com/users/{USERNAME}/repos?type=owner&sort=updated&per_page=100"


def fetch_public_repositories() -> list[dict]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "mananmodi1487-profile-metrics",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = Request(API_URL, headers=headers)
    with urlopen(request, timeout=25) as response:
        data = json.load(response)

    if not isinstance(data, list):
        raise ValueError("GitHub API returned an unexpected response.")

    return [
        repo for repo in data
        if isinstance(repo, dict)
        and not repo.get("private", True)
        and not repo.get("fork", False)
        and not repo.get("archived", False)
        and repo.get("name", "").lower() != USERNAME.lower()
    ]


def render_svg(repositories: list[dict] | None) -> str:
    now = datetime.now(timezone.utc).strftime("%d %b %Y").upper()

    if repositories is None:
        project_count = "—"
        language_count = "—"
        bars = (
            '<text x="650" y="170" fill="#aab6ad" font-family="Arial,sans-serif" '
            'font-size="16">Live repository data is temporarily unavailable.</text>'
        )
        footer = "The next scheduled refresh will retry the GitHub API."
    else:
        languages = Counter(
            repo["language"]
            for repo in repositories
            if isinstance(repo.get("language"), str) and repo["language"].strip()
        )
        project_count = str(len(repositories))
        language_count = str(len(languages))

        if languages:
            parts = []
            for index, (language, count) in enumerate(languages.most_common(5)):
                y = 116 + index * 25
                width = max(10, round(300 * count / max(languages.values())))
                label = html.escape(language)
                parts.append(
                    f'<text x="650" y="{y + 13}" fill="#d6dfd6" '
                    f'font-family="Arial,sans-serif" font-size="13">{label}</text>'
                    f'<rect x="790" y="{y}" width="300" height="9" rx="4.5" fill="#29382f"/>'
                    f'<rect x="790" y="{y}" width="{width}" height="9" rx="4.5" fill="url(#bar)"/>'
                    f'<text x="1100" y="{y + 13}" fill="#a7b6a9" '
                    f'font-family="Consolas,monospace" font-size="12" text-anchor="end">{count}</text>'
                )
            bars = "".join(parts)
        else:
            bars = (
                '<text x="650" y="170" fill="#aab6ad" font-family="Arial,sans-serif" '
                'font-size="16">No primary language metadata yet.</text>'
            )
        footer = (
            "Public, non-fork, non-archived project repositories. Language bars show "
            "GitHub's primary language per repository—not lines of code."
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="302" viewBox="0 0 1160 302" role="img" aria-labelledby="title desc">
  <title id="title">Manan Modi — public repository snapshot</title>
  <desc id="desc">Automatically refreshed public repository count and primary language distribution.</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#101715"/><stop offset="1" stop-color="#18221d"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#d6f19d"/><stop offset="1" stop-color="#80bd78"/>
    </linearGradient>
    <pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse">
      <path d="M26 0H0V26" fill="none" stroke="#9aaa9f" stroke-opacity=".055"/>
    </pattern>
  </defs>
  <rect x="1" y="1" width="1158" height="300" rx="20" fill="url(#bg)" stroke="#334239"/>
  <rect x="1" y="1" width="1158" height="300" rx="20" fill="url(#grid)"/>
  <path d="M34 75H1126" stroke="#617268" stroke-opacity=".35"/>
  <path d="M34 75H230" stroke="#b7e36b" stroke-width="2.5"/>
  <text x="36" y="48" fill="#eaf1e7" font-family="Arial,sans-serif" font-size="17" font-weight="700" letter-spacing="2.6">PUBLIC REPOSITORY SNAPSHOT</text>
  <text x="1123" y="47" fill="#91a095" font-family="Consolas,monospace" font-size="11" text-anchor="end">UPDATED ${now} / UTC</text>

  <rect x="36" y="100" width="250" height="145" rx="13" fill="#0d1411" stroke="#44584a"/>
  <text x="60" y="133" fill="#91a095" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="2">PUBLIC PROJECTS</text>
  <text x="58" y="205" fill="#d9f3a5" font-family="Arial,sans-serif" font-size="66" font-weight="700">${project_count}</text>
  <text x="60" y="228" fill="#829187" font-family="Arial,sans-serif" font-size="12">first-party repositories</text>

  <rect x="306" y="100" width="250" height="145" rx="13" fill="#0d1411" stroke="#44584a"/>
  <text x="330" y="133" fill="#91a095" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="2">PRIMARY LANGUAGES</text>
  <text x="328" y="205" fill="#d9f3a5" font-family="Arial,sans-serif" font-size="66" font-weight="700">${language_count}</text>
  <text x="330" y="228" fill="#829187" font-family="Arial,sans-serif" font-size="12">across public projects</text>

  <rect x="576" y="100" width="548" height="145" rx="13" fill="#0d1411" stroke="#44584a"/>
  <text x="605" y="92" fill="#91a095" font-family="Arial,sans-serif" font-size="11" font-weight="700" letter-spacing="2">LANGUAGE BY REPOSITORY</text>
  ${bars}

  <text x="36" y="277" fill="#819086" font-family="Arial,sans-serif" font-size="10">${html.escape(footer)}</text>
  <text x="1124" y="277" fill="#b7e36b" font-family="Consolas,monospace" font-size="10" text-anchor="end">MANANMODI1487</text>
</svg>'''


def main() -> int:
    output = Path(sys.argv[1] if len(sys.argv) > 1 else "profile-metrics.svg")
    output.parent.mkdir(parents=True, exist_ok=True)

    try:
        repositories = fetch_public_repositories()
        svg = render_svg(repositories)
    except (HTTPError, URLError, TimeoutError, ValueError, json.JSONDecodeError):
        svg = render_svg(None)

    output.write_text(svg, encoding="utf-8")
    print(f"Wrote {output} ({len(svg)} characters).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
