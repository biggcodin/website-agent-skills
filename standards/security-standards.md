# Security Standards

Shared security baseline for all skills. Security skills must prioritize
**authorized research, defensive practice, ethical assessment, and safe
execution**.

## Authorization and ethics (non-negotiable)

1. Only assess systems you own or have **explicit written permission** to
   assess. If authorization is unclear, stop and ask.
2. Never exploit, exfiltrate data, degrade availability, or persist access
   outside the agreed scope — even to "prove" a finding.
3. Findings are reported to the system owner. Do not publish exploit details
   for unpatched vulnerabilities.
4. Prefer passive discovery (reading code, headers, config) over active
   intrusion. Escalate invasiveness only when necessary and authorized.
5. Refuse requests to build offensive tooling, bypass protections on systems
   the requester does not own, or handle stolen data.

## Severity scale (use consistently in all reports)

| Level | Meaning | Example |
|-------|---------|---------|
| Critical | Exploitable without auth; full compromise or data breach | RCE, auth bypass, SQL injection dumping user data |
| High | Significant compromise requires limited conditions | Stored XSS in admin panel, SSRF to internal metadata |
| Medium | Limited impact or requires user interaction/luck | Reflected XSS, CSRF on low-value action |
| Low | Minor impact, defense-in-depth issue | Missing security header, verbose error |
| Info | Hardening opportunity | Outdated but not vulnerable dependency |

Every finding includes: location (file/line or URL), evidence, attack
scenario, impact, remediation with concrete code or config, and confidence.

## Secure defaults

- Validate all input at trust boundaries; allowlist preferred over denylist.
- Encode output for its destination context (HTML, attribute, URL, JS, SQL).
- Parameterized queries only — never string-concatenate SQL.
- Deny by default for authorization; check on the server for every request.
- Use vetted crypto (platform libraries); never invent primitives; no
  homegrown hashing for passwords (use argon2/bcrypt/scrypt).
- Secrets live in secret managers or environment config — never in source.
- Fail closed: on auth errors, deny.
- Log security events without logging secrets or excessive PII.

## Reporting format (all security skills)

```
## Findings
### [SEVERITY] Title
- Location:
- Evidence:
- Attack scenario:
- Impact:
- Remediation:
- Confidence: confirmed / probable / possible
```

End every security report with: scope covered, scope not covered, methodology
limitations, and next recommended actions.

### Machine-readable finding contract

When findings must flow into trackers, dashboards, or CI gates, emit them in
the normalized JSON contract
[schemas/security-finding.schema.json](../schemas/security-finding.schema.json):
stable `id` + `fingerprint` for dedup, `evidence[]` with redacted excerpts,
`remediation[]` carrying a `fix_class` and a named `test_strategy`, and an
append-only `triage_history`. The schema is adapted from the normalized
finding schema in groundfeel/securityskills (MIT, © 2025 UnitOne.ai).
Secret redaction rules apply inside the JSON exactly as in prose: reference
secrets by name + last-4, never full values.

## Vulnerability class quick routing

- Injection (XSS, SQLi, command, template) → `web-vulnerabilities`
- SSRF, file upload, deserialization → `web-vulnerabilities`
- AuthN/AuthZ/session → `authn-authz`
- API design flaws → `api-security`
- Headers, CSP, cookies → `security-headers`
- Dependencies, SBOM, CI → `supply-chain-security`
- Prompt injection, agent tool abuse → `agent-security`

Full OWASP Top 10 mapping: [OWASP Top 10 2021 reference](../references/owasp-top-10-2021.md).

## Privacy baseline

- Collect the minimum personal data required for the feature.
- Know the data categories in play (PII, PHI, financial, children's data) and
  the applicable regimes (GDPR, CCPA, HIPAA) before designing storage.
- Encryption in transit (TLS 1.2+) and at rest for sensitive categories.
- Retention limits and deletion paths must exist for personal data.
