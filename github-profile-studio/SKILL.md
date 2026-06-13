---
name: github-profile-studio
description: Redesign, generate, and validate GitHub profile README portfolios with polished tech-style visuals and complete repository coverage. Use when the user asks to beautify a GitHub personal homepage, make a GitHub profile more professional, add all personal repositories/projects to a profile README, create a tech/cyber/AI-style GitHub profile, refresh badges/stats/project tables, or build a reusable GitHub profile README generation workflow using gh CLI and Markdown.
---

# GitHub Profile Studio

## Goal

Turn a GitHub profile README into a polished, honest, technology-forward portfolio that shows the person, the current direction, the strongest projects, and every public repository in a clear project index.

## Workflow

1. Resolve the GitHub owner and profile repository.
   - Use `gh api user --jq .login` when the user says "my GitHub".
   - The profile repo is usually `OWNER/OWNER`.
   - Use CLI/API access; do not require browser clicking.

2. Fetch repository data.

```bash
python github-profile-studio/scripts/profile_readme_builder.py \
  --owner OWNER \
  --display-name au \
  --out work/README.generated.md \
  --repos-json work/repos.json
```

3. Read references before editing:
   - `references/profile-design-system.md` for visual direction and GitHub Markdown constraints.
   - `references/repo-index-rules.md` for project classification and all-repo coverage.
   - `references/validation-checklist.md` before committing or pushing.

4. Design the profile as a portfolio, not a resume dump.
   - First viewport: name, positioning, tech-style visual signal, navigation.
   - Core story: what the user is building and learning.
   - Featured systems: 3 to 6 strongest projects.
   - Repository universe: every public repository, including profile repo, prototypes, archived work, forks, and learning traces when public.
   - Skill/learning map: how projects connect.
   - Next builds: concrete, honest next steps.

5. Preserve privacy and credibility.
   - Do not expose real names, emails, private dates, private relationships, private organizations, or old personal identifiers.
   - Do not overclaim expertise. Prefer "building", "learning", "practicing", and specific shipped artifacts.
   - Distinguish polished projects from prototypes and cleanup candidates.

6. Validate.
   - Render with GitHub Markdown API:

```bash
gh api --method POST /markdown -f mode=gfm -F text=@README.md
```

   - Confirm all public repositories appear in the README.
   - Run sensitive-term scans requested by the user.
   - Run `git diff --check`.
   - Push only after the rendered Markdown and repository coverage are clean.

## Design Rules

- Use a strong visual header, but avoid a wall of badges.
- Use restrained tech colors: dark base, cyan/blue/teal accent, one secondary accent.
- Keep the profile scannable on mobile by using short tables and compact cards.
- Use HTML tables only when they improve layout; keep plain Markdown tables for repository indexes.
- Use service cards carefully: capsule-render, readme-typing-svg, shields.io, and github-readme-stats are useful but should not dominate.
- Prefer project-specific descriptions over generic "AI-powered" language.
- Show all public repositories, even weak ones, with honest status labels.
- Add a "Next Builds" section so unfinished work looks intentional rather than abandoned.

## Output

When finished, report:

- profile repo changed
- repositories counted and listed
- design direction applied
- generated or edited files
- validation commands and results
- new skill repo or install location if applicable

## References

- `references/profile-design-system.md`: README layout, visual style, and GitHub Markdown constraints.
- `references/repo-index-rules.md`: all-repository listing, classification, and status language.
- `references/validation-checklist.md`: final verification steps.
- `scripts/profile_readme_builder.py`: generates a profile README from live GitHub repository data.
- `assets/tech-profile-template.md`: static template reference for manual edits.
