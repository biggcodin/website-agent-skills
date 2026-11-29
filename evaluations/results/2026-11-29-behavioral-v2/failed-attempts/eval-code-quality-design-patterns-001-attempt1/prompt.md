# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: code-quality/design-patterns
```markdown
---
name: design-patterns
description: >-
  Selects design patterns by matching the problem shape to pattern intent:
  creation (factory, builder), structural (adapter, decorator, facade), and
  behavioral (strategy, observer, state), each with misuse warnings, plus an
  anti-pattern list. Use when choosing a pattern, simplifying object
  construction, or decoupling components.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: design-patterns, factory, strategy, decoupling
  related: software-architecture, refactoring, clean-code, technical-debt, code-review
---

# Design Pattern Selection

Applies design patterns as named solutions to named problems: identify the
problem shape first, then match the pattern whose intent fits — and know
when the pattern is a misfit, because every pattern becomes an anti-pattern
in the wrong place.

## When to use

- Object construction is sprawling or needs many configuration variants.
- Two subsystems must cooperate despite incompatible interfaces.
- Behavior must vary per type or strategy without if-chains.
- Reviewing whether an existing pattern earns its complexity.

## When not to use

- The problem is architectural (module boundaries, dependency direction) —
  use `software-architecture`.
- Duplication is the issue — mechanical moves from `refactoring` may
  suffice without any pattern.
- "We might need flexibility later" — patterns are paid for now; wait for
  the third concrete case.

## Prerequisites

- The problem stated as a shape (creation, translation, varying behavior,
  event broadcast, state machine), not as "we should use X".
- Standards: ../../../standards/engineering-standards.md.

## Procedure

1. **State the problem shape in one sentence** without pattern vocabulary:
   "we build 6 variants of a report object from overlapping optional
   parts", "we call a vendor SDK whose interface will change".
2. **Match intent against the catalog** (tables below) — pick by intent,
   not by familiarity.
3. **Check the misuse warning** for the chosen pattern; each has a
   characteristic failure mode.
4. **Implement the minimal version** — the smallest structure that solves
   the stated shape. One interface, one factory; no registries or
   builders-of-builders.
5. **Name things after the domain**, keeping pattern vocabulary in the
   docs: `InvoiceBuilder`, `PaymentGatewayAdapter` — intent documented in
   a docstring, not broadcast in every class name.
6. **Record the decision** in an ADR or module docstring: shape → pattern
   → alternative rejected (ADR format in `software-architecture`).
7. **Re-check when the second variant arrives.** If the pattern's
   structure does not absorb the second real variant cleanly, the shape
   was wrong — refactor out (`refactoring`); do not patch the pattern.

### Creation patterns

| Pattern             | Use when                                                   | Misuse warning                                          |
|---------------------|-------------------------------------------------------------|---------------------------------------------------------|
| Factory (method)    | Which concrete class to build is decided by type/config     | A factory that just forwards to `new` with no decision inside is noise |
| Builder             | Many optional parts; same assembly, different result; immutable output | Builders for 2-field objects; the telescoping constructor was fine |
| (Avoid Singleton)   | —                                                            | Global mutable state, hidden dependencies, broken test isolation; prefer dependency injection |

### Structural patterns

| Pattern   | Use when                                              | Misuse warning                                          |
|-----------|-------------------------------------------------------|---------------------------------------------------------|
| Adapter   | Existing interface cannot change; must fit ours       | Stacking adapters on adapters — redesign instead        |
| Decorator | Add responsibilities dynamically, layered/composable  | Core behavior hidden under five wrapping layers         |
| Facade    | Subsystem legitimately complex; callers need one door | Facade becomes a god object swallowing the subsystem    |

### Behavioral patterns

| Pattern  | Use when                                              | Misuse warning                                          |
|----------|-------------------------------------------------------|---------------------------------------------------------|
| Strategy | One behavior with interchangeable algorithms, runtime-selected | Strategy for a single implementation "for flexibility" |
| Observer | Many dependents react to state changes; dependents unknown at publish time | Event spaghetti: untraceable implicit call chains; cap subscribers per event |
| State    | Behavior changes by internal state; transitions explicit | State machine for 2 booleans — plain conditions are simpler |

## Decision guidance

| Problem shape                                       | Pattern                        |
|-----------------------------------------------------|--------------------------------|
| Construct object from overlapping option sets       | Builder                        |
| Type/config decides which class to instantiate      | Factory method                 |
| Vendor/third-party interface must fit ours          | Adapter                        |
| Wrap behavior in stackable layers                   | Decorator                      |
| Hide N subsystem classes behind one door            | Facade                         |
| Algorithm swaps per request or tenant               | Strategy                       |
| Notify unknown dependents of changes                | Observer                       |
| Behavior follows an explicit lifecycle              | State                          |
| "It's global config, everyone needs it"             | DI + single owner — NOT Singleton |

## Anti-patterns (pattern-shaped code smells)

- **Singleton as default:** hidden coupling, test pollution, reset orders.
  Allowed only for genuinely stateless registries — and still prefer DI.
- **Premature abstraction:** one interface, one implementation, zero
  variations in sight — indirection with no payoff.
- **God object:** a Builder/Facade/Manager accumulating every
  responsibility — check cohesion (`software-architecture`).
- **Anemic domain model + "Manager" classes:** data bags plus procedural
  managers — push behavior back onto the data it belongs to.
- **Pattern-driven naming:** abstract-proxy-factory stacking is a design
  confession, not a design.

## Verification

- The problem shape is documented before/with the pattern (docstring, ADR).
- Each pattern class has >= 1 test exercising its actual purpose (builder
  builds variants; adapter translates; strategy selects).
- No pattern exists with a single implementation and no second on the
  horizon.
- Removing the pattern would require touching every caller (it leaks) —
  that is a finding.

## Failure handling

- Chosen pattern does not absorb the second variant: refactor back to
  duplication, then re-derive the shape — the wrong abstraction costs more
  than extra code.
- Observer chains untraceable: cap depth, namespace events, or replace
  with explicit orchestration on critical paths.
- Singleton must stay (framework constraint): wrap behind an interface for
  tests and document the reset procedure.

## Limitations

- This catalog covers the six highest-yield patterns; the full canon
  (Flyweight, Proxy, Mediator, Visitor, ...) follows the same method:
  shape first.
- Pattern benefit shows over time as variants arrive; re-evaluate after
  the second and third real case.

## Completion criteria

- Pattern chosen by a documented shape → intent match, misuse warning
  checked.
- Minimal implementation, domain-first naming, decision recorded.
- No anti-pattern from the list introduced or tolerated in touched code.

## References

- ../../../standards/engineering-standards.md

```

## Task
Audit `input/notification_service.py` using the design-patterns skill.
For each pattern-shaped construct in the file: state the problem shape
in one sentence without pattern vocabulary, decide keep / refactor-to-
minimal-pattern / remove, check the catalog's misuse warning for any
pattern you keep or introduce, and sketch the minimal implementation.
Name every anti-pattern from the skill's anti-pattern list that the file
exhibits, with evidence. Record the headline decision in the ADR-style
note format (shape → pattern → alternative rejected).

## Input

### File: input/notification_service.py
```
"""Notification dispatch for storefront events (orders, shipping, admin)."""

import datetime
from abc import ABC, abstractmethod


class AppConfig:
    """Global configuration. Use AppConfig() anywhere to read settings."""

    _instance = None
    settings = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def set(self, key, value):
        self.settings[key] = value


class SenderInterface(ABC):
    """Common interface for all senders. For future channels."""

    @abstractmethod
    def send(self, message: dict) -> bool:
        ...


class EmailSender(SenderInterface):
    """Sends transactional email through the SMTP relay."""

    def send(self, message: dict) -> bool:
        smtp_host = AppConfig().get("smtp_host", "localhost")
        # build MIME message, connect to smtp_host, send, return status
        return True


class SenderFactory:
    """Creates the right sender for a channel."""

    @staticmethod
    def create(channel: str) -> SenderInterface:
        # all channels go through email for now
        if channel == "email":
            return EmailSender()
        elif channel == "sms":
            return EmailSender()
        elif channel == "push":
            return EmailSender()
        return EmailSender()


class ReportBuilder:
    """Builds the daily notification report."""

    def __init__(self):
        self._parts = {}

    def with_title(self, title: str):
        self._parts["title"] = title
        return self

    def with_generated_at(self, when: datetime.datetime = None):
        self._parts["generated_at"] = (
            when or datetime.datetime.utcnow()
        ).isoformat()
        return self

    def build(self) -> dict:
        return self._parts


def notify_user(event: dict) -> None:
    channel = event.get("channel", "email")
    if channel == "email":
        sender = SenderFactory.create("email")
        sender.send({"to": event["email"], "subject": event["title"], "body": event["body"]})
    elif channel == "sms":
        sender = SenderFactory.create("sms")
        sender.send({"to": event["phone"], "text": event["body"]})
    elif channel == "push":
        sender = SenderFactory.create("push")
        sender.send({"device": event["device_id"], "alert": event["title"]})
    else:
        sender = SenderFactory.create("webhook")
        sender.send({"url": event["callback_url"], "payload": event})


def notify_admin(event: dict) -> None:
    channel = event.get("channel", "email")
    if channel == "email":
        SenderFactory.create("email").send(
            {"to": "ops@example.com", "subject": event["title"], "body": event["body"]})
    elif channel == "sms":
        SenderFactory.create("sms").send(
            {"to": AppConfig().get("ops_phone"), "text": event["body"]})
    elif channel == "push":
        SenderFactory.create("push").send(
            {"device": AppConfig().get("ops_device"), "alert": event["title"]})
    else:
        SenderFactory.create("webhook").send(
            {"url": AppConfig().get("ops_webhook"), "payload": event})


def daily_report():
    return ReportBuilder().with_title("Notification summary").build()

```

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

