# Validation Checklist

## Before Commit

- `gh repo list` data was fetched recently.
- Every public repository appears in the README.
- Profile repo appears either in the index or a meta section.
- Sensitive terms requested by the user are absent.
- No old real names, private emails, private-date content, or private relationship references.
- Badge links and image URLs render through GitHub Markdown API.
- Mermaid diagram renders or is simple enough to degrade gracefully.
- `git diff --check` passes.

## Commands

```bash
gh api --method POST /markdown -f mode=gfm -F text=@README.md
git diff --check
rg -n "USER_PROVIDED_SENSITIVE_TERMS" README.md
```

Confirm repo coverage:

```bash
gh repo list OWNER --visibility public --limit 200 --json name --jq '.[].name' |
while read repo; do
  rg -q "$repo" README.md || echo "missing $repo"
done
```

## Final Response

Mention:

- number of repositories included
- whether the README was rendered through GitHub Markdown API
- whether sensitive scan passed
- commit and push status
- any remaining design risk, such as external badge services
