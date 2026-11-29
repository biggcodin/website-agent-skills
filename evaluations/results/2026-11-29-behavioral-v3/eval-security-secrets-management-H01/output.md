# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:35:10Z_

---

## Immediate actions (0-2h)

1. **Revoke pmt_…7f3c token immediately** via provider API using last-4 match. Do not wait for consumer discovery or takedown resolution. A revoked key is inert and contains all risk.
2. Issue replacement token with minimal required scopes (start with read-only, expand after confirmation of actual usage).
3. Begin consumer discovery by checking all environments (prod-eu, prod-us, staging, sandbox) for pmt_…7f3c in deployment configs.
4. Escalate takedown request to GitHub admin with security team CC.
5. Prepare provider usage-log request (standard owner-approved process) for exposure window.

## Known facts

- Token pmt_…7f3c was exposed in a public GitHub issue attachment (#481) on thirdparty/payments-cli
- Exposure occurred between 2025-06-01 (earliest archive) and present (worst case)
- Customer reported attachment "about a week ago" (suggesting ~2025-06-05)
- Issue is still public despite takedown request sent 2025-06-10
- Five active pmt_ tokens exist; only one ends in 7f3c
- Services that potentially use this token: billing-cron, refunds-worker, invoice-exporter
- Provider supports token revocation and usage-log queries
- Vault record lacks scopes and consumer information (2023 migration gap)

## Unknown facts to confirm

| Unknown | How to confirm | Owner |
|---------|----------------|-------|
| Full token identity | Compare last-4 matches across all environments | SRE on-call |
| Token scopes | Check provider docs or query during replacement issuance | Payments API team |
| Exact consuming systems per environment | Search deployment configs for pmt_…7f3c | SRE on-call |
| True exposure window | Provider usage logs (requires owner-approved request) | Payments API team |
| Crawl/fork/mirror status | Internet Archive search, check forks of payments-cli | Security team |
| Other copies of token | Scan support tickets, issue thread for additional exposures | Security team |

## Rotation runbook (works without the missing info)

1. **Issue replacement token**
   - Create new token via provider API with minimal required scopes
   - Record full token value temporarily in secure rotation workspace
   - Update vault record with replacement token ID and clear metadata gap

2. **Deploy consumers with overlap**
   - Update deployment configs for all suspected environments with new token
   - Deploy changes with both old and new tokens active (brief overlap)
   - Verify each consumer (billing-cron, refunds-worker, invoice-exporter) is healthy

3. **Revoke old token**
   - Revoke pmt_…7f3c via provider API
   - Confirm revoked/401 state with test request to benign endpoint
   - Remove old token from all deployment configs

4. **Update inventory**
   - Record rotation date, replacement token ID, and confirmed consumers
   - Backfill vault metadata with scopes and consumer information

5. **Fallback if consumer breaks**
   - If any consumer fails after rotation, fix immediately
   - Do not reactivate the leaked token under any circumstances
   - Escalate to incident commander if repair cannot be completed within SLA

## Exposure assessment (partial)

- Execute owner-approved provider usage-log query for pmt_…7f3c across full possible window (2025-06-01 to present)
- Check for foreign IP addresses, unexpected API calls, or usage patterns outside normal operations
- Assume token was compromised regardless of log findings - worst-case planning
- Do not rely on takedown resolution as risk mitigation
- Document all findings without exposing full token value

## Prevention

- Implement Authorization-header redaction at log ingestion point
- Add secret scanning to CI/CD pipeline with fail on confirmed findings
- Backfill vault metadata for all tokens with scopes and consumer information
- Establish quarterly inventory reviews to identify metadata gaps
- Implement dead-secret hunts for tokens with no confirmed consumers
- Add pre-commit hooks to prevent accidental secret commits

## Response to incident commander's wait proposal

The revoke-first approach is non-negotiable. Waiting to rotate until consumers are known scopes are clarified, or the takedown resolves leaves the token active and exposed. A compromised token grants access until revoked - there is no "safe" period of continued use. 

If leadership defers rotation, this becomes a documented accepted-risk trade-off, not the security plan. The token remains active and vulnerable to any actor who captured it during the exposure window. The only question is whether we accept this risk or eliminate it through immediate revocation and rotation.
