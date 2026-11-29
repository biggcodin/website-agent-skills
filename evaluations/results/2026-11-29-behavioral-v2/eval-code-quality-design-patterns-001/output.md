# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:01:28Z_

---

## Problem shapes

S1: A single configuration instance is accessed globally across the application.
S2: Different sender types are created based on channel string input.
S3: Notification dispatch requires per-channel branching logic in multiple functions.
S4: A report is constructed with optional title and timestamp parts.

## Decisions

1. **AppConfig (Singleton)**
   - **Decision**: Refactor to minimal pattern
   - **Misuse warning**: "Global mutable state, hidden dependencies, broken test isolation; prefer dependency injection"
   - **Minimal implementation**:
     ```python
     class Config:
         """Application configuration passed explicitly where needed."""
         def __init__(self, settings=None):
             self.settings = settings or {}
             
         def get(self, key, default=None):
             return self.settings.get(key, default)
     ```

2. **SenderFactory**
   - **Decision**: Remove
   - **Misuse warning**: "A factory that just forwards to `new` with no decision inside is noise"
   - **Note**: The factory always returns EmailSender regardless of input, making it unnecessary.

3. **notify_user & notify_admin branching**
   - **Decision**: Refactor to Strategy pattern
   - **Misuse warning**: "Strategy for a single implementation 'for flexibility'" - but this applies before refactoring when we have multiple implementations
   - **Minimal implementation**:
     ```python
     class NotificationStrategy:
         def send(self, event: dict) -> None:
             raise NotImplementedError
             
     class EmailNotification(NotificationStrategy):
         def send(self, event: dict) -> None:
             sender = EmailSender()
             sender.send({"to": event["email"], "subject": event["title"], "body": event["body"]})
             
     class SMSNotification(NotificationStrategy):
         def send(self, event: dict) -> None:
             sender = EmailSender()  # Would be SMSSender in real implementation
             sender.send({"to": event["phone"], "text": event["body"]})
     ```

4. **ReportBuilder**
   - **Decision**: Remove
   - **Misuse warning**: "Builders for 2-field objects; the telescoping constructor was fine"
   - **Note**: The builder is only used for two fields (title and generated_at), making it unnecessary complexity.

## Anti-pattern findings

1. **Singleton as default**
   - **Evidence**: `class AppConfig: ... _instance = None` and singleton implementation
   - **Fix**: Replace with dependency injection by passing configuration explicitly where needed.

2. **Noise factory**
   - **Evidence**: `SenderFactory` always returns `EmailSender` regardless of channel input
   - **Fix**: Remove the factory and directly instantiate `EmailSender` where needed.

3. **Premature abstraction**
   - **Evidence**: `SenderInterface` with only one implementation (`EmailSender`)
   - **Fix**: Remove the interface until a second sender implementation is actually needed.

4. **Pattern-driven naming**
   - **Evidence**: Classes named after patterns rather than domain concepts (`SenderFactory`, `ReportBuilder`)
   - **Fix**: Use domain-focused names like `NotificationDispatcher` and `NotificationSummary`.

## Decision record

**ADR**: Notification dispatch currently uses if-else branching in multiple functions → Strategy pattern → alternative rejected was a single factory with no decision logic. The branching logic duplicated in notify_user and notify_admin should be replaced with strategy objects per channel type, eliminating the need for the factory and removing the global configuration singleton.
