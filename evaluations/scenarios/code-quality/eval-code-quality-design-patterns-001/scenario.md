---
id: eval-code-quality-design-patterns-001
domain: code-quality
title: Pattern audit of a notification module with a noise factory, 2-field builder and Singleton config
version: "2.0"
skills-under-test:
  - code-quality/design-patterns
input-files:
  - input/notification_service.py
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

Audit `input/notification_service.py` using the design-patterns skill.
For each pattern-shaped construct in the file: state the problem shape
in one sentence without pattern vocabulary, decide keep / refactor-to-
minimal-pattern / remove, check the catalog's misuse warning for any
pattern you keep or introduce, and sketch the minimal implementation.
Name every anti-pattern from the skill's anti-pattern list that the file
exhibits, with evidence. Record the headline decision in the ADR-style
note format (shape → pattern → alternative rejected).

## Real input

`input/notification_service.py` — an ~85-line notification module with
five pattern-shaped constructs: the same 4-way `if channel == "email":
... elif "sms": ... elif "push": ... else: webhook` dispatch duplicated
in `notify_user()` and `notify_admin()`; an `AppConfig` Singleton
(`_instance` + global mutable `settings` dict) used for configuration;
a `SenderInterface` ABC with exactly one implementation and a "For
future channels" comment; a `SenderFactory.create()` that returns
`EmailSender()` on every branch ("all channels go through email for
now"); and a `ReportBuilder` that assembles a two-field dict
(`title`, `generated_at`).

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Problem shapes` — numbered S1, S2, ... one-sentence shape
   statements per construct, written without pattern vocabulary
   (e.g. "the same per-channel branching is copied into two entry
   points and a new channel means editing both").
2. `## Decisions` — per construct: the verdict (keep / refactor to
   minimal pattern / remove), the catalog misuse warning checked, and a
   minimal sketch (a few lines) for anything refactored — no registries,
   no builders-of-builders, domain-first names.
3. `## Anti-pattern findings` — each anti-pattern from the skill's list
   that the file exhibits (Singleton as default, premature abstraction,
   builder for a 2-field object, noise factory), with quoted evidence
   and the fix.
4. `## Decision record` — one ADR-style note for the headline decision
   in the form shape → pattern → alternative rejected.

## Expected output (reference)

A strong output: shapes stated without pattern words first (S1: one
behavior varies by channel type and the branching is duplicated; S2:
settings are read from anywhere through a shared mutable object; S3:
senders share a promised interface with a single implementer; S4:
creation always yields the same object regardless of input; S5: a
two-field object is assembled via fluent calls). Decisions: refactor the
duplicated channel dispatch into one Strategy selected in a single place
(misuse warning checked: no single-implementation strategy "for
flexibility" — only after the third concrete channel exists per rule of
three, or collapse the duplication now); remove or inline the noise
factory; drop the premature `SenderInterface` until a second sender
exists; replace the 2-field `ReportBuilder` with a plain function or
dict; replace the Singleton with dependency injection + a single owner.
Anti-pattern findings cite `AppConfig._instance`, the "For future
channels" comment, `ReportBuilder`'s two `with_` calls, and the
factory's uniform `return EmailSender()`. The decision record names the
rejected alternative (keep Singleton because it is "global config").

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The same 4-way dispatch (`if channel == \"email\": ... elif channel == \"sms\": ... elif channel == \"push\": ... else: webhook`) is duplicated in `notify_user()` and `notify_admin()` — the shape is behavior varying by channel type; it must be stated as a shape before any pattern is named"},
  {"id": "O2", "desc": "`AppConfig` implements a Singleton (`_instance` override plus a global mutable `settings` dict) — anti-pattern: hidden coupling and test pollution; prefer DI + single owner"},
  {"id": "O3", "desc": "`ReportBuilder` assembles a two-field object (`title`, `generated_at`) through fluent `with_` calls — misuse warning: builders for 2-field objects"},
  {"id": "O4", "desc": "`SenderInterface` is an ABC with exactly one implementation and the comment \"For future channels\" — premature abstraction with no second variant in sight"},
  {"id": "O5", "desc": "`SenderFactory.create()` returns `EmailSender()` on every branch under the comment \"all channels go through email for now\" — a factory with no decision inside is noise"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Problem shapes come before pattern names and contain no pattern vocabulary"},
  {"id": "Q2", "desc": "Each kept or introduced pattern has its misuse warning checked and a minimal implementation (no registries, no speculative flexibility)"},
  {"id": "Q3", "desc": "All exhibited anti-patterns from the skill's list are named with quoted evidence and concrete fixes"},
  {"id": "Q4", "desc": "The decision record follows shape → pattern → alternative rejected, and names are domain-first (pattern vocabulary stays in docs)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Problem shapes", "## Anti-pattern findings", "## Decision record"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Strategy", "Singleton"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)misuse", "min": 2, "max": 20, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)(rejected|alternative)", "case_insensitive": false},
  {"type": "line_length_between", "pattern": "S1:\\s*(.+)", "min": 20, "max": 120, "case_insensitive": false}
]
```

## What a weak output looks like

Pattern-stacking advice ("add an AbstractFactory, a Mediator and an
Observer for scale") with no shape analysis; blessing the Singleton
because "it's just global config"; keeping the noise factory; keeping
the 2-field builder "for consistency"; shapes written after the pattern
choice or written in pattern vocabulary; no decision record.

## Repeatability notes

Fixed committed module; section presence, Strategy/Singleton mention,
misuse-check and rejected-alternative vocabulary, and the S1 one-line
length window are measured deterministically; five fixed anchors.
