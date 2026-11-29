# Documentation Standards

Shared documentation baseline for this repository and for skills that produce
or edit documentation.

## Documentation types and their jobs

| Type | Question it answers | Location |
|------|--------------------|----------|
| README | What is this and how do I use it in 5 minutes? | repo root / package root |
| Reference | What are the exact inputs, outputs, options? | API docs, schemas |
| How-to guides | How do I accomplish a specific task? | docs/, task-oriented |
| Architecture | Why is it built this way? What are the trade-offs? | docs/architecture.md |
| Process | How does the team work (review, release, security)? | CONTRIBUTING.md, SECURITY.md |

Do not mix types in one document. A README that becomes an architecture
treatise serves nobody.

## Writing rules

1. **One idea per section**, with a heading that states the idea.
2. **Active voice, present tense, concrete nouns.** "The validator rejects
   duplicate names" not "Duplicate names are rejected by the validation
   system."
3. **Examples before abstraction.** Show a working snippet, then explain.
4. **No orphan claims.** Numbers have sources; requirements have criteria;
   "fast" says nothing — "p95 under 200 ms on staging" does.
5. **Test every command** you write. A doc command that fails is a defect.
6. **Links must resolve.** Relative links inside the repo; stable URLs outside.

## Structure conventions

- Every document starts with a one-paragraph summary of what it covers and
  who it is for.
- Use tables for structured facts (thresholds, options, severity scales).
- Use checklists only for things that are actually checked.
- Keep lines under ~100 characters where practical; keep paragraphs under
  6 lines.

## Markdown style

- ATX headings (`#`), sentence case, one h1 per document.
- Fenced code blocks with language tags.
- Bullets for unordered lists; numbers only when order matters.
- Bold for UI labels and key terms on first use; italics sparingly.

## Maintenance rules

- Docs change in the same commit as the behavior they describe.
- Every doc has a maintenance owner (noted at review time, not in the file).
- Stale docs are fixed or deleted in the PR that notices them — not filed
  away for later.
- Generated content (e.g., the skill catalog) is marked as generated with its
  generator command and is never hand-edited.

## Changelog discipline

- User-visible changes only, grouped: Added / Changed / Deprecated / Removed /
  Fixed / Security.
- Each entry names the affected skill or component.
