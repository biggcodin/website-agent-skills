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
