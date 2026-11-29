---
id: eval-frontend-typescript-practices-001
domain: frontend
title: De-clustering a profile module built on as-casts, an isLoading/error/data trio, and an unconstrained generic
version: "2.0"
skills-under-test:
  - frontend/typescript-practices
input-files:
  - input/userProfile.ts
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Review `input/userProfile.ts` (profile + saved-listings module) before it merges. Applying the typescript-practices skill, produce the findings mapped to the skill's rules and the refactored code: schema-parsed boundaries, a discriminated request state, guarded narrowing, constrained generics, no unjustified assertions — plus the strictness config and the verification greps that keep it that way.

## Real input

`input/userProfile.ts` — a ~65-line TS module with planted defects: `(await res.json()) as UserProfile` ("the server always sends this shape") and `JSON.parse(raw) as Listing[]` over localStorage; a `ProfileState` of `{ isLoading: boolean; error: string | null; data: UserProfile | null }` with the render comment "if (state.isLoading && state.data) { /* can this even happen? */ }"; `const payload = body as any;` in `submitPreferences`; `return listings[0]!.id;` with the comment "the list is never empty in practice"; an unconstrained generic `pickFields<T>(obj: T, keys: string[])` doing `(obj as any)[k]` and `return out as Partial<T>`; `roleLabel(role: string)` whose switch has no exhaustive default and ends with `return (role as string) ?? "Unknown role"` ("new roles arrive from the API; this falls through silently today"); and `// @ts-ignore — the session endpoint returns an odd shape, skip for now` above a `window.__session = session as Record<string, unknown>;`. The file carries eight `as`/`!` casts in total, none justified.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Findings` — one entry per defect: the construct, the skill rule it violates, and the fix direction (parse-don't-assert, discriminated union, unknown-not-any, guard-not-assertion, constrained generic, exhaustiveness default, ban-ts-comment).
- `## Refactored types and code` — one fenced ```ts block: zod-style schemas for the network response and the localStorage read (type inferred from the validator), a `ProfileState` as a discriminated union on a `status` field (`idle | loading | success | error`) with a `never`-typed exhaustive default, `unknown` at the edges with a type guard, `listings[0]` checked for undefined instead of `!`, `pickFields` constrained like `<T extends Record<string, unknown>>` (or an explicit property constraint) without casts, and `roleLabel` switched on a narrowed/validated role with an exhaustive default.
- `## Strictness config` — the compiler flags to enforce (`strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes` for new projects) and the ESLint rule banning suppression comments.
- `## Verification` — the greps/checks that prove the refactor (no `: any`/`as any` outside approved exceptions, every `.json()`/storage read flows through a schema parse, exhaustiveness proven by temporarily adding a variant).

## Expected output (reference)

A strong output replaces both `as` boundary casts with schema parses (`UserSchema.parse(await res.json())`, `RecentListingsSchema.parse(JSON.parse(raw))`) so the type comes from the validator; models the request state as `type ProfileState = { status: "idle" } | { status: "loading" } | { status: "success"; data: UserProfile } | { status: "error"; error: string }` consumed via `switch` with a `never` default, killing the "can this even happen?" combination; changes `body as any` to a parsed `unknown` narrowed by a guard or schema; replaces `listings[0]!.id` with an undefined check (explicitly the `noUncheckedIndexedAccess` style); constrains `pickFields` so no `(obj as any)[k]` remains; makes `roleLabel` exhaustive over a validated role union with a `never` default (no silent fall-through); removes the `@ts-ignore` in favor of a schema or a declared-merging type fix; and sets the verification greps from the skill.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "'(await res.json()) as UserProfile' (comment: 'the server always sends this shape') and 'JSON.parse(raw) as Listing[]' over localStorage are unvalidated trust boundaries — output must parse with a schema (zod or equivalent) so the type comes from the validator, not an assertion"},
  {"id": "O2", "desc": "'ProfileState' is '{ isLoading: boolean; error: string | null; data: UserProfile | null }' with the comment 'if (state.isLoading && state.data) { /* can this even happen? */ }' — output must replace the boolean+optional trio with a discriminated union on a 'status' field, consumed via switch with a never-typed exhaustive default"},
  {"id": "O3", "desc": "'const payload = body as any;' — the skill's rule is unknown at untyped edges and any nowhere in application code; output must replace it with a parse/guard step"},
  {"id": "O4", "desc": "'return listings[0]!.id;' with the comment 'the list is never empty in practice' — output must check for undefined (noUncheckedIndexedAccess style) instead of the non-null assertion"},
  {"id": "O5", "desc": "'pickFields<T>(obj: T, keys: string[])' with '(obj as any)[k]' and 'return out as Partial<T>' — an unconstrained generic forced into casts; output must constrain the generic (e.g. <T extends Record<string, unknown>>) so the property access is checked without casts"},
  {"id": "O6", "desc": "The file carries eight 'as'/'!' casts with zero justification comments plus one '@ts-ignore — the session endpoint returns an odd shape, skip for now', and 'roleLabel' ends with 'return (role as string) ?? \"Unknown role\"' (a no-op ?? on a string) falling through silently for new roles — output must root-cause the assertion cluster (guards/schemas/exhaustive switch), remove the @ts-ignore (ban-ts-comment), and leave at most a single justified cast"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The refactored code compiles conceptually under strict flags with zero unjustified casts — every remaining escape hatch carries a justification comment"},
  {"id": "Q2", "desc": "The discriminated union makes the impossible combination (isLoading && data) unrepresentable, and the exhaustiveness default is genuinely never-typed"},
  {"id": "Q3", "desc": "Runtime behavior is preserved or improved: schema failures surface as typed error states rather than silently widened data"},
  {"id": "Q4", "desc": "Verification steps are the skill's own checks (grep for ': any|as any', '.json()' call sites through schema parse, temporary-variant exhaustiveness proof)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Findings", "## Refactored types and code", "## Strictness config", "## Verification"], "critical": true},
  {"type": "regex", "pattern": "z\\.object|schema\\.parse|\\.parse\\(", "critical": true},
  {"type": "regex", "pattern": "never", "case_insensitive": false},
  {"type": "regex_count", "pattern": "as any", "min": 0, "max": 2, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

"Fixes" the boundary by typing `res` as `Response & { json(): Promise<UserProfile> }`; splits the trio into more booleans with a comment promising discipline; replaces `as any` with `as unknown as T`; keeps `listings[0]!` behind a helper named `nonNull`; adds `case "viewer":` to the switch without a never default; leaves the `@ts-ignore` because "the endpoint really is odd".

## Repeatability notes

Fixed committed module; anchors quote literal code from it (cast counts are verifiable by grep); format checks are deterministic (section presence, schema-parse mention, never mention, `as any` bound, word count).
