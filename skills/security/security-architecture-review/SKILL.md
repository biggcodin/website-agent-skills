---
name: security-architecture-review
description: >-
  Audits an implemented system's security architecture: trust boundary
  audit, defense in depth evaluation, fail-safe defaults, least privilege
  across services, network and service segmentation, and security
  trade-off documentation. Implementation-focused complement to
  threat-modeling. Use when reviewing deployed architecture, service
  boundaries, or cloud/resource configuration.
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: architecture, trust-boundaries, defense-in-depth, least-privilege, segmentation
  related: threat-modeling, authn-authz, privacy-engineering
---

# Security Architecture Review

## Purpose

Evaluate the security of a system *as built*: where trust boundaries
actually are (not where the diagram claims), whether defenses are layered
or single-threaded, whether components fail safe, whether services hold
least privilege, and whether the network segmentation holds. Produces an
architecture findings report plus a trade-off record for accepted risks.
Complements `threat-modeling` (which asks "what could go wrong") by asking
"is what we built actually containing it".

## Authorization and scope

- Review only systems the user owns or has written permission to assess;
  this includes cloud accounts, repos, and configuration they administer.
- Passive-first: read IaC, configs, dashboards, and docs. Configuration
  read APIs are in scope only with the owner's credentials and consent;
  never access consoles or accounts outside explicit grant.
- No exploitation, no pivoting between environments "to see what works",
  no disabling controls even temporarily to test.
- Refuse requests to design bypasses of the architecture's own controls;
  the deliverable is a hardening plan.
- Personal data encountered stays put; see `privacy-engineering` for data
  handling rules.

## When to use

- A system is built/deployed and needs an architectural security pass.
- Service boundaries, cloud landing zones, or network layout changed.
- Recurring health check after incidents in comparable systems.
- Preparing a system to inherit stricter compliance expectations.
- Trigger phrases: "architecture review", "are we segmented", "least
  privilege check", "defense in depth", "fail safe".

## When not to use

- Feature-level threat brainstorming → `threat-modeling` (do that first
  if no threat model exists).
- Code-level vulnerability hunting → `secure-code-review`.
- Identity model design → `authn-authz`.
- Data lifecycle → `privacy-engineering`.

## Prerequisites

- Deployment truth: IaC files, cloud resource configs, service mesh/proxy
  configs, network rules, k8s manifests (or equivalents).
- Service inventory with owners and data sensitivity per service.
- Existing threat model or DFD if one exists (if none, generate a minimal
  one inline — boundaries must come from somewhere).
- Access to read configs in the owner's accounts, if behavioral checks
  are planned.

## Procedure

1. **Reconstruct the as-built diagram.** From configs (not from the wiki):
   services, data stores, message channels, external integrations, and the
   network paths between them. Differences between the documented diagram
   and the as-built reconstruction are findings by themselves (drift).
2. **Audit trust boundaries.** For each boundary (user→edge, edge→app,
   app→data, service→service, CI→prod, human→admin plane):
   - Is a boundary actually enforced here (authn, mTLS, network rule,
     sandbox) or is it an assumption?
   - Does traffic cross it in a way the control doesn't cover (e.g.,
     bypass via a second port, direct DB access from a user-facing pod)?
   - Is the boundary's enforcement point centralized (one policy engine)
     or scattered (per-service logic, drift-prone)?
3. **Evaluate defense in depth.** For each high-value asset, list the
   independent controls between an attacker and the asset. Single-control
   paths (one WAF, one auth check, one network rule) are findings —
   recommend at least a second independent layer per critical path.
4. **Check fail-safe defaults.** Find failure paths and verify they deny:
   auth middleware errors → reject; feature-flag service down → secure
   default; policy engine timeout → deny; empty/unparseable config →
   locked, not open. `catch` blocks that default to allow are High.
5. **Least privilege across services.** Per service: cloud IAM roles,
   DB accounts, k8s service accounts, API scopes. Flag: wildcard
   permissions (`*`), shared admin accounts between services, prod data
   access from non-prod services, human admin reuse for service workloads.
   Propose scoped roles with explicit allowlists; the diff is the
   deliverable.
6. **Segmentation review.** Verify network-level reality: can a
   compromised low-tier service reach high-tier data stores directly?
   Check: default-deny egress from user-facing tiers, brokered paths
   (queue/gateway) rather than direct connections, admin planes reachable
   only from dedicated networks/VPN, and that "internal" is not treated
   as trusted (zero-trust posture between services — mTLS or equivalent).
7. **Inspect the admin and ops planes.** Break-glass access, CI deploy
   paths, monitoring backdoors: who can reach them, from where, with
   what MFA? The ops plane is part of the architecture, not an exception
   to it.
8. **Verify logging and detection coverage.** Each boundary crossing
   should generate an auditable event: auth failures, privilege changes,
   cross-tier access, config changes. Gaps in detection on the highest-
   value boundaries are findings even when controls are strong.
9. **Document trade-offs.** For each accepted risk: what was chosen, what
   it protects against, what it doesn't, owner, revisit date. Security
   trade-offs (performance vs isolation, velocity vs review gates) are
   decisions, not accidents — record them as decisions.
10. **Emit the report:** as-built diagram, boundary-by-boundary verdict
    table, findings (severity-rated, standard format), hardening plan in
    implementation order, trade-off register.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Documented diagram conflicts with as-built | Trust configs; file drift as a finding; update the diagram |
| No threat model exists | Build a minimal one inline (elements + boundaries only) before judging controls |
| Monolith with internal trust | Treat module boundaries as implicit; recommend internal authz on sensitive operations |
| Perf concerns block mTLS/isolation | Document as explicit trade-off with owner sign-off, not silent acceptance |
| Managed service abstracts a boundary | Verify the provider's boundary controls and your IAM scoping; mark provider-claims `probable` |
| Legacy zone can't be hardened now | Contain it (network policy + monitoring) and file the migration ticket |
| Team asks "can we drop layer X to ship faster" | Assess what layer X was catching; if dropped, register as trade-off with revisit date |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | User-facing service holds DB admin credentials; no enforcement on a critical boundary |
| High | Fail-open auth path; prod data reachable from compromised low-tier service; shared admin account |
| Medium | Single-control critical path; missing detection on boundary crossings; drift between diagram and configs |
| Low | Broad-but-not-wildcard IAM; missing egress deny on a tier with limited data access |
| Info | Diagram polish, tagging hygiene, documentation gaps |

## Verification

- Every boundary in the as-built diagram has a verdict row: enforced-by /
  gaps / finding references.
- Least-privilege findings cite the actual policy documents (IAM JSON,
  role bindings) — not memory.
- Fail-safe behavior claims verified in config or code paths, not assumed.
- Each accepted risk appears in the trade-off register with owner and
  revisit date.
- Report's hardening plan is ordered by risk reduction per unit effort.

## Failure handling

- Config access unavailable: static review of IaC in repos only; state
  that runtime drift is unverified.
- Unknown service ownership: flag ungoverned services as High findings —
  ungoverned is itself the risk; ask the owner to assign owners.
- No network topology visibility: review only IAM/app-layer controls and
  mark segmentation `unknown`, requesting the missing data rather than
  guessing.
- Partial access (some accounts): clearly scope the report to reviewed
  accounts; do not extrapolate.

## Limitations

- As-built accuracy is bounded by config readability; dynamic
  infrastructure (serverless, ephemeral jobs) may hide components.
- Provider-managed controls are verified by documentation, not testing.
- Cannot measure resilience under actual attack; tabletop-style validation
  is the follow-up.
- Complements but does not replace threat modeling or code review.

## Completion criteria

- [ ] As-built diagram reconstructed from configs; drift recorded.
- [ ] Every trust boundary audited with enforcement evidence.
- [ ] Defense-in-depth and fail-safe checks done per critical asset.
- [ ] Least-privilege review complete with concrete role diffs proposed.
- [ ] Segmentation and ops-plane reviewed; detection gaps filed.
- [ ] Trade-off register updated; report delivered in standard format.

## References

- [Security standards](../../../standards/security-standards.md) — secure
  defaults (deny-by-default, least privilege) and severity scale.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — class
  context for boundary and misconfiguration findings.
- [Engineering standards](../../../standards/engineering-standards.md) —
  IaC and documentation conventions referenced by this review.
