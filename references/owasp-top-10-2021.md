# OWASP Top 10 (2021) Reference

Shared mapping for security skills. Source of truth:
https://owasp.org/Top10/ — verify current details there when precision
matters. This summary is for routing and triage.

| # | Category | What it covers | Typical evidence | Primary skill |
|---|----------|----------------|------------------|---------------|
| A01 | Broken Access Control | Missing authz checks, IDOR, forced browsing, privilege escalation | Endpoint reachable with altered ID/role; admin APIs unguarded | authn-authz, api-security |
| A02 | Cryptographic Failures | Weak/no encryption, hardcoded keys, weak hashing, TLS misconfig | Plain-text transport of secrets, md5/sha1 passwords, keys in repo | secure-coding, secrets-management |
| A03 | Injection | SQL/NoSQL/command/LDAP/XSS/template injection | Concatenated queries, `innerHTML`, shell interpolation of user input | web-vulnerabilities |
| A04 | Insecure Design | Missing security controls by design; no threat model; trust abuse | No rate limits on sensitive ops; client-trusted prices | threat-modeling |
| A05 | Security Misconfiguration | Default creds, verbose errors, open cloud storage, missing headers | Directory listing, stack traces, permissive CORS | security-headers |
| A06 | Vulnerable Components | Outdated libraries with known CVEs | Outdated dependency manifests, abandoned packages | supply-chain-security |
| A07 | Auth Failures | Credential stuffing, weak passwords, session handling flaws | No rate limiting on login; sessions never expire | authn-authz |
| A08 | Integrity Failures | Untrusted deserialization, unverified updates, insecure CI/CD | `pickle.loads` on user data, unsigned releases, unpinned actions | supply-chain-security, web-vulnerabilities |
| A09 | Logging/Monitoring Failures | No audit trail for security events; logs unavailable | Login attempts unlogged; no alerting on auth failures | vulnerability-assessment |
| A10 | SSRF | Server fetches attacker-controlled URLs | URL params fetched server-side; internal endpoints reachable | web-vulnerabilities |

## Triage shortcuts

- "Can I access another user's data by changing an ID?" → A01 (IDOR)
- "Does user input reach a query/command/template?" → A03
- "Does the server fetch a URL I control?" → A10
- "Is the response rendered as HTML without encoding?" → A03 (XSS)
- "Any secret in code/config/history?" → A02
- "Is the dependency lockfile stale with known CVEs?" → A06

## OWASP ASVS positioning

ASVS (Application Security Verification Standard) provides verification
levels L1–L3. Default scope for reviews in this library: **L1** (baseline for
all applications), escalating to L2 for apps handling sensitive data and L3
for high-value targets. Map findings to ASVS chapter IDs when the user needs
formal compliance evidence: https://owasp.org/www-project-application-security-verification-standard/
