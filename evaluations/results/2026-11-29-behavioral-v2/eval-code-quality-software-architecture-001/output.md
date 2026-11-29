# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:02:39Z_

---

## Dependency violations

1. `domain/billing/invoice.py` → `stripe_sdk`, `sqlalchemy` (infra/db), `infra/payments.refunder` - **VIOLATION**: Domain layer importing infrastructure directly. - **DISPOSITION**: Fix now via port - extract a payments interface in domain/billing that infra/payments implements.

2. `domain/billing/refund_policy.py` → `infra/db.models` - **VIOLATION**: Domain layer depending on infrastructure data models. - **DISPOSITION**: Fix now via port - create domain models that map from infrastructure models.

3. `infra/notifications` → domain/billing, domain/catalog, app/checkout, app/fulfillment, web - **VIOLATION**: Infrastructure layer reaching upward into domain and application layers. - **DISPOSITION**: Fix now via port - move notification logic to application layer and have infrastructure implement notification delivery ports.

4. `app/checkout` → web.http - **VIOLATION**: Application layer depending on interface layer. - **DISPOSITION**: Fix now via port - extract HTTP interface concerns into the web module only, app/checkout should not depend on web internals.

## Coupling and cohesion

1. `billing/reports.py` (9 importers, ≥ 8 boundary-review threshold)
   - **Coupling issue**: This module has excessive fan-out, causing ripple effects across the system.
   - **Change reasons**: Payment reporting, tax reporting, audit export, and nightly reconciliation all depend on this single module.
   - **Plan**: Split into domain-specific reporting modules: `billing/reports/payment.py`, `billing/reports/tax.py`, and `billing/reports/audit.py`. Each should have a single responsibility and be imported only by the modules that need that specific reporting capability.

2. `infra/notifications` (3 unrelated change reasons → split by responsibility)
   - **Cohesion issue**: Three unrelated concerns (email templates, SMS gateway, audit hooks) bundled together.
   - **Change reasons**: SMS provider swap (F2), audit export (F3), guest checkout notifications (F5).
   - **Plan**: Split into three separate packages: `infra/email` (templates and delivery), `infra/sms` (SMS provider integration), and `infra/audit` (compliance event capture). This aligns with the single responsibility principle.

3. `app/checkout` fan-out (6 dependencies)
   - **Coupling issue**: High fan-out from checkout to multiple modules creates ripple effects during changes.
   - **Change reasons**: F1 promo codes and F5 guest checkout both required coordinated changes across multiple modules.
   - **Plan**: Introduce a checkout application service that coordinates between domain modules without direct dependencies. Extract payment orchestration into a dedicated service that checkout can use.

## ADR-001: Payments as a separate port

## Status     accepted (2026-01-31)
## Context    Domain/billing directly imports stripe_sdk and infra dependencies, creating tight coupling. Payment features (F1, F5) require coordinated changes across modules, increasing release risk. Refactoring attempts stalled without a written decision.
## Decision   Extract a payments port interface in domain/billing; infra/payments implements this interface. Staged migration via expand-contract: first add the port alongside existing direct imports, then migrate callers to use the port, finally remove direct imports.
## Consequences  +: decoupled domain from payment provider, enables payment provider swaps without domain changes, reduces ripple effects during payment feature changes
                 -: requires contract tests between domain port and infra implementation, temporary code duplication during migration
## Rejected   Keeping direct imports in domain/billing (increases coupling, violates dependency direction, makes payment provider changes riskier)

## Fitness functions

1. **Dependency direction rule**
   - **CI check**: Import linter rule forbidding `domain → infra` imports. Configured to fail CI on new violations.
   - **Baseline**: Existing violations in `domain/billing/invoice.py` and `domain/billing/refund_policy.py` are grandfathered with tracking issues.
   - **Implementation**: Python AST-based linter that checks import paths and flags violations from domain to infrastructure packages.

2. **Module size budgets**
   - **CI check**: Per-module maximum of 500 lines of code and 20 files. Exceeding thresholds triggers alerts and PR comments.
   - **Budgets**:
     - Domain modules: max 300 LOC, 15 files
     - Application modules: max 500 LOC, 25 files
     - Infrastructure modules: max 400 LOC, 20 files
   - **Implementation**: GitHub Action that measures module sizes on PR changes and fails if budgets are exceeded.

3. **Contract tests for decoupled modules**
   - **CI check**: Automated tests between domain/billing payments port and infra/payments implementation.
   - **Tests**: Verify that the port interface is fully implemented and that payment operations work end-to-end.
   - **Implementation**: pytest-based contract tests in a separate `tests/contracts` package, run in CI.

Rule-of-three disposition for notifications split: Third real case arrived (F3 audit log export, F5 guest checkout notifications, plus F2 SMS provider swap).
