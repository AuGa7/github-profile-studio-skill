# Repository Index Rules

## Coverage

The repository index must include every current public repository returned by:

```bash
gh repo list OWNER --visibility public --limit 200 --json name,description,url,homepageUrl,primaryLanguage,stargazerCount,forkCount,updatedAt,isArchived,isFork
```

Include:

- profile repository
- polished projects
- skills
- demos
- prototypes
- forks
- archived repositories
- learning notebooks
- empty or placeholder repositories, if public

Do not include:

- private repositories
- repositories from unrelated organizations unless the user asks
- deleted or renamed repos that are no longer public

## Classification

Use honest, compact labels:

| Signal | Type |
| --- | --- |
| Name ends with `-skill` or description mentions Codex skill | Codex skill |
| Repo name equals owner login | Profile system |
| Description says prototype or primary language is HTML/JS app-like | Prototype |
| Description says placeholder, early, practice, learning | Early experiment / Learning notebook |
| `isFork` is true | Fork |
| `isArchived` is true | Archive |

## Status

Use:

- `Active`: current, useful, documented, or recently built.
- `Rebuild candidate`: useful idea but needs a clearer implementation.
- `Needs cleanup`: learning or old repo that should be cleaned, archived, or rewritten.
- `Archived`: public but intentionally retired.
- `Fork`: forked project.
- `Profile`: the profile repository itself.

## Ordering

Recommended order:

1. Current flagship projects.
2. Useful skills/tools.
3. Prototypes.
4. Profile/meta repository.
5. Early experiments and learning traces.
6. Forks or archives.

## Description Rewrite

Descriptions should say what the repo is, not just repeat the name.

Weak:

- "AI app"
- "test"
- "my project"

Better:

- "AI-assisted Bible study and reflection prototype."
- "Codex skill for auditing production UI states."
- "Early GitHub learning notebook and practice repository."
