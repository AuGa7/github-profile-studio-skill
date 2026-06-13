#!/usr/bin/env python3
"""Generate a polished GitHub profile README from live repository data."""

from __future__ import annotations

import argparse
import json
import subprocess
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import quote


FIELDS = [
    "name",
    "description",
    "url",
    "homepageUrl",
    "primaryLanguage",
    "stargazerCount",
    "forkCount",
    "updatedAt",
    "isArchived",
    "isFork",
]


@dataclass
class Repo:
    name: str
    description: str
    url: str
    language: str
    is_archived: bool
    is_fork: bool
    updated_at: str


def run_gh(owner: str) -> list[dict]:
    cmd = [
        "gh",
        "repo",
        "list",
        owner,
        "--visibility",
        "public",
        "--limit",
        "200",
        "--json",
        ",".join(FIELDS),
    ]
    result = subprocess.run(cmd, check=True, text=True, capture_output=True)
    return json.loads(result.stdout)


def load_repos(owner: str, repos_json: Path | None) -> list[dict]:
    if repos_json and repos_json.exists():
        return json.loads(repos_json.read_text(encoding="utf-8"))
    data = run_gh(owner)
    if repos_json:
        repos_json.parent.mkdir(parents=True, exist_ok=True)
        repos_json.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return data


def normalize(raw: dict) -> Repo:
    language = ""
    primary = raw.get("primaryLanguage")
    if isinstance(primary, dict):
        language = primary.get("name") or ""
    return Repo(
        name=raw.get("name") or "",
        description=raw.get("description") or "",
        url=raw.get("url") or "",
        language=language or "Markdown",
        is_archived=bool(raw.get("isArchived")),
        is_fork=bool(raw.get("isFork")),
        updated_at=(raw.get("updatedAt") or "")[:10],
    )


def repo_type(repo: Repo, owner: str) -> str:
    text = f"{repo.name} {repo.description}".lower()
    if repo.is_fork:
        return "Fork"
    if repo.is_archived:
        return "Archive"
    if repo.name.lower() == owner.lower():
        return "Profile system"
    if repo.name.endswith("-skill") or "codex skill" in text:
        return "Codex skill"
    if "prototype" in text or repo.language in {"HTML", "JavaScript", "TypeScript"}:
        return "Prototype"
    if any(word in text for word in ["learning", "practice", "placeholder", "early"]):
        return "Learning trace"
    return "Project"


def repo_status(repo: Repo, owner: str) -> str:
    text = f"{repo.name} {repo.description}".lower()
    if repo.is_archived:
        return "Archived"
    if repo.is_fork:
        return "Fork"
    if repo.name.lower() == owner.lower():
        return "Profile"
    if any(word in text for word in ["placeholder", "early", "practice", "learning"]):
        return "Needs cleanup"
    if "prototype" in text:
        return "Rebuild candidate"
    return "Active"


def sort_key(repo: Repo, owner: str) -> tuple[int, str]:
    kind = repo_type(repo, owner)
    order = {
        "Codex skill": 0,
        "Prototype": 1,
        "Profile system": 2,
        "Project": 3,
        "Learning trace": 4,
        "Fork": 5,
        "Archive": 6,
    }
    return (order.get(kind, 9), repo.name.lower())


def badge(label: str, color: str) -> str:
    safe_label = quote(label.replace("-", "--"))
    return f"https://img.shields.io/badge/{safe_label}-{color}?style=flat-square"


def render_featured(repos: list[Repo], owner: str) -> str:
    featured = [repo for repo in repos if repo_type(repo, owner) == "Codex skill"][:4]
    if not featured:
        featured = repos[:4]

    cells = []
    colors = ["0a84ff", "7c3aed", "4338ca", "14b8a6"]
    for index, repo in enumerate(featured):
        desc = repo.description or "Public project."
        color = colors[index % len(colors)]
        cells.append(
            "\n".join(
                [
                    '    <td width="50%">',
                    f'      <h3><a href="{repo.url}">{repo.name}</a></h3>',
                    f"      <p>{desc}</p>",
                    "      <p>",
                    f'        <img src="{badge(repo_type(repo, owner), color)}" alt="{repo_type(repo, owner)}" />',
                    f'        <img src="{badge(repo.language, "3776ab")}" alt="{repo.language}" />',
                    "      </p>",
                    "    </td>",
                ]
            )
        )

    rows = []
    for idx in range(0, len(cells), 2):
        second = cells[idx + 1] if idx + 1 < len(cells) else '    <td width="50%"></td>'
        rows.append("\n".join(["  <tr>", cells[idx], second, "  </tr>"]))
    return "\n".join(["<table>", *rows, "</table>"])


def render_repo_table(repos: list[Repo], owner: str) -> str:
    lines = [
        "| Repository | Type | Status | Stack | What it is |",
        "| --- | --- | --- | --- | --- |",
    ]
    for repo in sorted(repos, key=lambda item: sort_key(item, owner)):
        desc = repo.description or "Public repository."
        lines.append(
            f"| [{repo.name}]({repo.url}) | {repo_type(repo, owner)} | {repo_status(repo, owner)} | {repo.language} | {desc} |"
        )
    return "\n".join(lines)


def render_readme(owner: str, display_name: str, tagline: str, repos: list[Repo]) -> str:
    repo_count = len(repos)
    typing_lines = quote(
        "Building useful projects in public.;"
        "Turning rough ideas into clearer systems.;"
        "Keeping every public repository visible and honest."
    )
    tagline_encoded = quote(tagline)
    featured = render_featured(sorted(repos, key=lambda item: sort_key(item, owner)), owner)
    repo_table = render_repo_table(repos, owner)

    return f"""<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,38:0f172a,72:2563eb,100:14b8a6&height=250&section=header&text={quote(display_name)}&fontSize=72&fontColor=ffffff&fontAlignY=34&desc={tagline_encoded}&descSize=18&descAlignY=56&animation=fadeIn" alt="{display_name} profile header" />
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=22&duration=2600&pause=900&color=22D3EE&center=true&vCenter=true&width=900&lines={typing_lines}" alt="Typing animation" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Public%20Repos-{repo_count}-22d3ee?style=for-the-badge&logo=github&logoColor=white" alt="{repo_count} public repositories" />
  <img src="https://img.shields.io/badge/Focus-GitHub%20Portfolio-2563eb?style=for-the-badge&logo=github&logoColor=white" alt="GitHub Portfolio" />
  <img src="https://img.shields.io/badge/Style-Tech%20System-14b8a6?style=for-the-badge" alt="Tech System" />
</p>

## Signal

> {tagline}

## Featured Systems

{featured}

## Repository Universe

All current public repositories are listed here.

{repo_table}

## Next Builds

| Priority | Build |
| --- | --- |
| 1 | Keep this README generated from live GitHub repository data. |
| 2 | Add stronger examples and screenshots to the most useful repositories. |
| 3 | Rebuild, archive, or clarify older public repositories. |
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a polished GitHub profile README.")
    parser.add_argument("--owner", help="GitHub owner/login.")
    parser.add_argument("--display-name", default="au", help="Display name for the header.")
    parser.add_argument(
        "--tagline",
        default="Building a public lab for AI-assisted workflows, frontend systems, and practical tools.",
        help="Profile positioning line.",
    )
    parser.add_argument("--out", type=Path, help="README output path.")
    parser.add_argument("--repos-json", type=Path, help="Read/write repository JSON cache.")
    parser.add_argument("--self-test", action="store_true", help="Run internal test.")
    return parser.parse_args()


def self_test() -> int:
    raw = [
        {
            "name": "demo-skill",
            "description": "Codex skill for profile demos.",
            "url": "https://github.com/example/demo-skill",
            "primaryLanguage": {"name": "Python"},
            "isArchived": False,
            "isFork": False,
            "updatedAt": "2026-01-01T00:00:00Z",
        },
        {
            "name": "example",
            "description": "Profile README.",
            "url": "https://github.com/example/example",
            "primaryLanguage": None,
            "isArchived": False,
            "isFork": False,
            "updatedAt": "2026-01-01T00:00:00Z",
        },
    ]
    repos = [normalize(item) for item in raw]
    text = render_readme("example", "ex", "Testing profile generation.", repos)
    assert "demo-skill" in text
    assert "example" in text
    assert "Public%20Repos-2" in text
    assert "Repository Universe" in text
    print("self-test ok")
    return 0


def main() -> int:
    args = parse_args()
    if args.self_test:
        return self_test()
    if not args.owner:
        raise SystemExit("--owner is required unless --self-test is used")
    if not args.out:
        raise SystemExit("--out is required unless --self-test is used")
    raw_repos = load_repos(args.owner, args.repos_json)
    repos = [normalize(item) for item in raw_repos]
    readme = render_readme(args.owner, args.display_name, args.tagline, repos)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(readme, encoding="utf-8")
    print(f"wrote {args.out} with {len(repos)} repositories")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
