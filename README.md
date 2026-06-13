<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,45:2563eb,100:14b8a6&height=190&section=header&text=GitHub%20Profile%20Studio&fontSize=42&fontColor=ffffff&fontAlignY=38&desc=Generate%20polished%20tech-style%20profile%20READMEs%20with%20complete%20repo%20coverage.&descSize=14&descAlignY=60&animation=fadeIn" alt="GitHub Profile Studio" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Codex-Skill-111827?style=for-the-badge&logo=openai&logoColor=white" alt="Codex Skill" />
  <img src="https://img.shields.io/badge/Output-Profile%20README-2563eb?style=for-the-badge&logo=github&logoColor=white" alt="Profile README" />
  <img src="https://img.shields.io/badge/Repo%20Coverage-All%20Public%20Repos-14b8a6?style=for-the-badge" alt="All Public Repos" />
  <img src="https://img.shields.io/badge/License-MIT-111827?style=for-the-badge" alt="MIT License" />
</p>

`github-profile-studio` is a Codex skill for redesigning GitHub profile READMEs into polished tech-style portfolios while making sure every public repository appears in the project index.

## 为什么做这个

一个好的 GitHub 首页不只是好看，还要让别人快速知道：

- 你正在做什么
- 哪些项目最值得看
- 所有公开仓库分别处在什么状态
- 哪些是成熟项目，哪些是原型或学习痕迹
- 下一步会继续打磨什么

这个 skill 把这些动作变成可重复流程：用 `gh` 抓仓库数据，生成全项目索引，再按科技风 profile 模板组织内容。

## What It Includes

| Part | Purpose |
| --- | --- |
| `SKILL.md` | Workflow for redesigning, generating, and validating a GitHub profile README. |
| `scripts/profile_readme_builder.py` | Fetches public repos with `gh` and generates a tech-style README. |
| `references/profile-design-system.md` | Layout, visual style, and GitHub Markdown constraints. |
| `references/repo-index-rules.md` | Rules for including and classifying every public repository. |
| `references/validation-checklist.md` | Render, privacy, repo coverage, and git checks. |
| `assets/tech-profile-template.md` | Static template reference for manual edits. |

## Quick Use

```bash
python github-profile-studio/scripts/profile_readme_builder.py \
  --owner AuGa7 \
  --display-name au \
  --out README.md \
  --repos-json work/repos.json
```

Then render-check with:

```bash
gh api --method POST /markdown -f mode=gfm -F text=@README.md
```

## Install

```bash
cp -R github-profile-studio ~/.codex/skills/github-profile-studio
```

Then invoke it in Codex:

```text
Use $github-profile-studio to redesign this GitHub profile README, fetch all public repositories with gh, and build a polished tech-style project portfolio.
```

## License

MIT
