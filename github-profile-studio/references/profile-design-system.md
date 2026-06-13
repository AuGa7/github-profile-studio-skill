# Profile Design System

## Structure

Use this structure for a polished GitHub profile README:

1. Visual header
   - Capsule/banner image with the display name.
   - One sentence of positioning in the banner or immediately below it.
   - 3 to 5 badges max in the first viewport.

2. Navigation
   - 4 to 6 anchors.
   - Keep labels short: Signal, Featured, Repositories, Stack, Next.

3. Signal / Snapshot
   - Explain what the person is building now.
   - Use 2x2 HTML table cards when the profile needs a tech portfolio feel.

4. Featured systems
   - Use 2x2 cards for the strongest projects.
   - Each card needs: link, one-line purpose, small badge row.

5. Repository universe
   - Plain Markdown table.
   - Include every current public repository.
   - Be honest about prototypes, archived work, forks, and cleanup candidates.

6. Skill or learning map
   - Use Mermaid only when it clarifies the system.
   - Keep diagram labels short so GitHub mobile rendering stays readable.

7. Activity / stats
   - Optional.
   - Keep to one or two cards.
   - Do not let stats replace project explanation.

8. Next builds
   - Concrete next steps.
   - Makes unfinished repos feel transparent and alive.

## Visual Language

Good tech portfolio signals:

- dark base: `#020617`, `#0f172a`, `#0d1117`
- accent: cyan `#22d3ee`, blue `#2563eb`, teal `#14b8a6`
- restrained secondary accent: violet `#7c3aed` or indigo `#4338ca`
- monospace typing animation only near the top
- compact badges and clear table hierarchy

Avoid:

- too many animated widgets
- huge badge walls
- unrelated trophies
- unreadable neon palettes
- fake seniority claims
- private personal details

## GitHub Markdown Constraints

- GitHub strips many CSS styles. Prefer tables, images, badges, Mermaid, and plain Markdown.
- Do not rely on custom CSS.
- HTML tables render well but can be cramped on mobile; keep content short.
- External image services can fail. Use alt text everywhere.
- Markdown API rendering is the fastest validation:

```bash
gh api --method POST /markdown -f mode=gfm -F text=@README.md
```

## Copy Tone

Prefer:

- "Building useful Codex skills in public."
- "Turning rough ideas into clearer systems."
- "Learning in public."
- "Rebuild candidate."
- "Practice repository."

Avoid:

- "Expert", "master", "guru", unless supported by the work.
- "Revolutionary", "10x", "magic", "best ever".
- Personal names the user asked to hide.
