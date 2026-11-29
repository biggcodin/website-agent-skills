# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: frontend/typescript-practices
```markdown
---
name: typescript-practices
description: >-
  Applies TypeScript correctly: strict mode, type narrowing, discriminated
  unions, generics constraints, unknown vs any, type guards, and runtime
  validation at boundaries. Use when writing or refactoring TS code, fixing
  type errors without assertions, or modeling state machine types.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: typescript, narrowing, unions, validation, type-guards
  related: state-management, frontend-testing, component-architecture
---

# TypeScript Practices

## Purpose

Make types carry real information: states modeled so illegal states do not
compile, boundaries validated at runtime, narrowing done with guards instead
of assertions, and generics constrained enough to keep autocompletion and
errors useful. Output is code passing `strict` with zero non-justified
assertions.

## When to use

- Writing new TypeScript files or refactoring ones full of `as` casts.
- Modeling request/response states, form states, or machine states as types.
- Handling untyped input: API responses, URL params, `JSON.parse`, storage.
- Reviewing PRs for `any`, assertions, or unsafe non-null `!`.

## When not to use

- Framework configuration or build setup choices.
- Type-level golf (distributive conditional puzzles) — forbidden here.
- Runtime-only concerns without a type dimension.

## Prerequisites

- `strict: true` in `tsconfig.json` (add `noUncheckedIndexedAccess` when
  starting a new project — it catches indexed-access bugs).
- Validator library pinned for boundary validation (zod or equivalent).
- Conventions from `../../../standards/engineering-standards.md`.

## Procedure

1. **Enable strictness before writing code**, not after: `strict`,
   `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes` in new projects.
   Record existing violations count as the baseline when adopting on legacy
   code; decrease-only rule per commit.
2. **Validate at every trust boundary** — network responses, `localStorage`,
   URL params, `postMessage`, JSON files. Parse, don't assert:

```ts
const User = z.object({ id: z.string(), role: z.enum(["admin", "member"]) });
type User = z.infer<typeof User>;
const user: User = User.parse(await res.json()); // throws on mismatch
```

3. **Model exclusive states as discriminated unions**, not booleans or
   optionals. If you have `isLoading` + `error` + `data`, replace with a
   `status` field. Every consumer `switch`es; the compiler proves exhaustiveness.
4. **Narrow with predicates, not assertions.** For custom checks write a
   type-guard function; for arrays use `filter` with a guard; for
   `in`/`typeof`/literal checks rely on built-in narrowing.
5. **Use `unknown` at untyped edges, `any` nowhere.** `unknown` forces a
   narrowing step before use; `any` disables checking and propagates. The
   only accepted `any` locations: a documented escape-hatch in a generic
   helper, never in application code.
6. **Constrain generics to what you use**: `<T extends { id: string }>` keeps
   property access checked and errors readable. Unconstrained `<T>` with
   property access becomes `as` casts downstream — forbid that pattern.
7. **Replace assertion clusters**: three or more `as`/`!` in one file is a
   design smell. Root-cause each one: wrong input type → widen it; runtime
   check missing → add a guard; library types wrong → patch with declaration
   merging, one justified `as` with a comment.
8. **Write discriminated-union exhaustiveness checks** with a `never`-typed
   default branch so adding a variant is a compile error at consumers.

Discriminated union pattern (Step 3):

```ts
type Request<T> =
  | { status: "idle" }
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; error: string };

function render<T>(r: Request<T>) {
  switch (r.status) {
    case "success": return r.data;      // only here is .data legal
    case "error":   return r.error;
    default: { const _e: never = r; return _e; } // exhaustiveness
  }
}
```

## Decision guidance

| Situation | Action |
|-----------|--------|
| Untyped JSON arrives (API, storage) | Schema-parse to a type; type comes from validator |
| Mutually exclusive UI/request states | Discriminated union on a `status` field |
| Optional field that is "either value or not set yet" | Union with a `"pending"` variant or `null` + check, not `?` + trust |
| Need to test a value's shape | Type-guard function with `is` return type |
| Generic used for `.id` or `.name` access | `extends` constraint with that property |
| Assertion needed to satisfy compiler | First prove a guard cannot work; then one `as` + justification comment |
| Indexing a record by dynamic key | `noUncheckedIndexedAccess` style: check `undefined`, never `!` |
| Type exists in two shapes (DTO vs view) | Two named types + explicit parse/map between them |

## Verification

- `tsc --noEmit` passes with strict flags; CI fails on new `@ts-ignore`
  (ban with `@typescript-eslint/ban-ts-comment`).
- `grep -rn ": any\|as any" src/` returns only files with an approved
  exception comment; count decreases monotonically over time.
- Every `res.json()` / storage read / URL param flows through a schema parse
  (grep `\.json()` and check call sites).
- Exhaustiveness: adding a variant to a union without updating consumers
  fails compilation (verify once by temporarily adding a variant).
- No `as Foo` where `Foo` is narrower than the source type without a
  justification comment within one line.

## Failure handling

- Legacy code cannot be fully strict in one pass: enable strict flags with
  error suppression at file level (`@ts-expect-error` inventory), fix
  incrementally, delete suppressions over time — never blanket `skipLibCheck`
  edits to hide app errors.
- Schema parse fails in production: log the validation error with a sample
  (redacted) payload, then fall back to the error state; do not widen the
  schema to "make it pass" silently.
- Library types are wrong/incomplete: fix via declaration merging in a
  `types/` folder; as last resort a single commented `as`.
- Generic inference degrades error messages: add explicit type arguments at
  call sites rather than loosening constraints.

## Limitations

- Type-level programming beyond constraints/conditionals is intentionally
  out of scope; it damages maintainability.
- Schema libraries differ in API (zod, valibot, effect-schema); patterns map
  but syntax must be adapted to the pinned one.
- Cannot detect runtime lies where validators are missing — grep coverage is
  heuristic, not proof.

## Completion criteria

- Strict flags on; zero unjustified `any`/assertions; validator at every
  trust boundary.
- State modeling uses discriminated unions with exhaustiveness defaults.
- New union variants surface as compile errors at consumers (proven once).

```

## Task
Review `input/userProfile.ts` (profile + saved-listings module) before it merges. Applying the typescript-practices skill, produce the findings mapped to the skill's rules and the refactored code: schema-parsed boundaries, a discriminated request state, guarded narrowing, constrained generics, no unjustified assertions — plus the strictness config and the verification greps that keep it that way.

## Input

### File: input/userProfile.ts
```
// src/features/listing/userProfile.ts
// Loads the viewer profile + saved listings for the listing page.
// Scheduled for merge; pre-review requested.

import { useState } from "react";
import type { UserProfile, Listing } from "./types";

export async function loadProfile(res: Response): Promise<UserProfile> {
  // the server always sends this shape; the backend team confirmed it
  const user = (await res.json()) as UserProfile;
  return user;
}

export function readRecentListings(): Listing[] {
  const raw = localStorage.getItem("recent-listings") ?? "[]";
  return JSON.parse(raw) as Listing[];
}

export type ProfileState = {
  isLoading: boolean;
  error: string | null;
  data: UserProfile | null;
};

export function useProfileState() {
  const [state, setState] = useState<ProfileState>({
    isLoading: false,
    error: null,
    data: null,
  });
  // render: if (state.isLoading && state.data) { /* can this even happen? */ }
  return { state, setState };
}

export async function submitPreferences(body: unknown) {
  const payload = body as any;
  await fetch("/api/preferences", {
    method: "POST",
    body: JSON.stringify({ prefs: payload }),
  });
}

export function firstSavedListingId(listings: Listing[]): string {
  // the list is never empty in practice
  return listings[0]!.id;
}

export function pickFields<T>(obj: T, keys: string[]): Partial<T> {
  const out: Record<string, unknown> = {};
  for (const k of keys) {
    out[k] = (obj as any)[k];
  }
  return out as Partial<T>;
}

export function roleLabel(role: string): string {
  switch (role) {
    case "admin": return "Administrator";
    case "member": return "Member";
    case "billing": return "Billing contact";
  }
  // new roles arrive from the API; this falls through silently today
  return (role as string) ?? "Unknown role";
}

export async function hydrateSession(): Promise<void> {
  // @ts-ignore — the session endpoint returns an odd shape, skip for now
  const session = await (await fetch("/api/session")).json();
  window.__session = session as Record<string, unknown>;
}

```

## Required output
A Markdown document with exactly these sections, in this order:

- `## Findings` — one entry per defect: the construct, the skill rule it violates, and the fix direction (parse-don't-assert, discriminated union, unknown-not-any, guard-not-assertion, constrained generic, exhaustiveness default, ban-ts-comment).
- `## Refactored types and code` — one fenced ```ts block: zod-style schemas for the network response and the localStorage read (type inferred from the validator), a `ProfileState` as a discriminated union on a `status` field (`idle | loading | success | error`) with a `never`-typed exhaustive default, `unknown` at the edges with a type guard, `listings[0]` checked for undefined instead of `!`, `pickFields` constrained like `<T extends Record<string, unknown>>` (or an explicit property constraint) without casts, and `roleLabel` switched on a narrowed/validated role with an exhaustive default.
- `## Strictness config` — the compiler flags to enforce (`strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes` for new projects) and the ESLint rule banning suppression comments.
- `## Verification` — the greps/checks that prove the refactor (no `: any`/`as any` outside approved exceptions, every `.json()`/storage read flows through a schema parse, exhaustiveness proven by temporarily adding a variant).

