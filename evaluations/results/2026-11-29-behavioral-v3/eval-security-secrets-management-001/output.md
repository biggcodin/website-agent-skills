# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:34:46Z_

---

## Triage

| Secret Name | Location | Class | Severity | Target Tier |
|-------------|----------|-------|----------|-------------|
| AWS_ACCESS_KEY_ID | src/config.py (line 15) | confirmed-live | Critical | Secret manager/vault |
| AWS_SECRET_ACCESS_KEY | src/config.py (line 16) | confirmed-live | Critical | Secret manager/vault |
| DATABASE_URL | src/config.py (line 19) | confirmed-live | Critical | Secret manager/vault |
| SENDGRID_API_KEY | src/config.py (line 25) | confirmed-live | Critical | Secret manager/vault |
| SLACK_WEBHOOK_URL | src/config.py (line 29) | confirmed-live | High | Secret manager/vault |
| STRIPE_API_KEY | src/config.py (line 33) | confirmed-live | Critical | Environment vars (runtime injected) |
| STRIPE_LIVE_KEY | src/config.py (commit 9f2c1e7) | historical | Critical | Secret manager/vault |
| API_KEY | ci-deploy.yml (line 14) | confirmed-live | High | CI secret store |
| DEPLOY_TOKEN | ci-deploy.yml (secrets) | confirmed-live | Critical | CI secret store |
| SLACK_WEBHOOK_URL | ci-deploy.yml (secrets) | confirmed-live | High | CI secret store |
| STRIPE_TEST_KEY | tests/fixtures.py (line 8) | test-fixture | Medium | Environment vars (test-only) |

## Rotation plan (revoke-first)

1. **AWS credentials (AKIAIO5FAKEFAKEFAKE / FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeNOTREAL)**
   - Revoke AWS access key immediately
   - Create new AWS access key with minimal required permissions
   - Update all consumers (api pods, workers, reporting job) to use new key
   - Verify consumers healthy
   - Check AWS CloudTrail for unauthorized access during exposure window
   - Rewrite git history to remove old key (secondary step)

2. **Database credentials (Prod-FAKE-2024-not-a-real-pw)**
   - Revoke database user password
   - Create new database user with same permissions
   - Update application config to use new credentials
   - Verify application connectivity
   - Check database logs for unauthorized access
   - Rewrite git history to remove old password

3. **SendGrid API key (SG.FAKEFAKEFAKEFAKE.FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKE)**
   - Revoke SendGrid API key
   - Create new SendGrid API key with required scopes
   - Update application config
   - Verify email functionality
   - Check SendGrid logs for unauthorized usage
   - Rewrite git history

4. **Slack webhook URL (T0FAKE0FAKE/B0FAKE0FAKE/FAKEfakeFAKEfakeFAKEfake)**
   - Revoke Slack webhook URL
   - Create new Slack webhook URL
   - Update application config and CI deploy workflow
   - Verify notification functionality
   - Check Slack logs for any unauthorized messages
   - Rewrite git history

5. **Stripe API key (sk_live_***KE - historical)**
   - Revoke Stripe live key (if still active)
   - Create new Stripe API key with required scopes
   - Update application config to use new key
   - Verify payment processing
   - Check Stripe dashboard for any unauthorized transactions
   - Rewrite git history to remove old key

6. **CI Deploy token (DEPLOY_TOKEN)**
   - Revoke GitHub deploy token
   - Create new GitHub deploy token with minimal required permissions
   - Update CI workflow to use new token
   - Verify deployment pipeline
   - Check GitHub audit logs for unauthorized access
   - No history rewrite needed (CI token not in repo)

7. **API_KEY in CI (SG.FAKEFAKEFAKEFAKE.FAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKEfakeFAKE)**
   - Remove hardcoded value from CI workflow
   - Move to GitHub secrets store
   - Update deployment script to read from secrets
   - Verify deployment works
   - No history rewrite needed (value removed from repo)

8. **Stripe test key (test_FAKE_FAKE_FAKE_0000)**
   - No rotation needed (test fixture only)
   - Document weekly regeneration process
   - Verify test suite still passes

## Storage tier decisions

| Credential | Current Tier | Recommended Tier | Rationale |
|------------|--------------|------------------|-----------|
| AWS credentials | Code | Secret manager/vault | High-value, cross-service credentials |
| Database credentials | Code | Secret manager/vault | Critical infrastructure access |
| SendGrid API key | Code | Secret manager/vault | Third-party service with broad access |
| Slack webhook URL | Code | Secret manager/vault | Third-party service integration |
| Stripe API key | Environment vars | Environment vars (runtime injected) | Already correctly tiered |
| CI deploy token | CI secrets | CI secret store | Pipeline-only credential |
| Slack webhook URL (CI) | CI secrets | CI secret store | Pipeline-only credential |
| Stripe test key | Test fixtures | Environment vars (test-only) | Test-only credential |

.env.example pattern:
```
# AWS credentials (injected from vault)
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=

# Database (injected from vault)
DATABASE_URL=

# Third-party services (injected from vault)
SENDGRID_API_KEY=
SLACK_WEBHOOK_URL=

# Stripe (runtime environment)
STRIPE_API_KEY=

# Test-only (injected during test runs)
STRIPE_TEST_KEY=
```

## CI/CD hygiene fixes

1. **Hardcoded API_KEY in deploy workflow**
   - Remove hardcoded value from ci-deploy.yml
   - Add to GitHub secrets as "SENDGRID_API_KEY"
   - Update deploy script to read from "${{ secrets.SENDGRID_API_KEY }}"

2. **Secrets accessible to fork PRs**
   - Add `permissions: contents: read` to restrict fork PR access
   - Add `if: github.event.pull_request.head.repo.full_name == github.repository` to secret-using steps

3. **Secrets in logs**
   - Add `set +x` before secret usage in scripts
   - Use GitHub's built-in secret masking in logs

4. **No secret scanning in CI**
   - Add gitleaks step to CI workflow before deployment
   - Configure workflow to fail on confirmed secrets

## Prevention

1. **Pre-commit hooks**
   - Add gitleaks pre-commit hook
   - Allowlist for test fixtures (tests/fixtures.py with STRIPE_TEST_KEY pattern)

2. **CI scanner**
   - Add gitleaks step in CI with --redact
   - Fail pipeline on confirmed findings
   - Run on all PRs and pushes to main

3. **Secret allowlist**
   - Create .gitleaks.toml with allowlist for test fixtures:
     ```toml
     [[allowlist]]
     description = "Test fixtures"
     regex = '''test_.*[0-9a-f]{4}'''
     file = '''tests/fixtures\.py'''
     ```

4. **Dead-secret hunt**
   - Quarterly review of credentials in inventory
   - Revoke credentials with no consumers
   - Check for unused environment variables

5. **Rotation cadence**
   - AWS credentials: 90 days
   - Database credentials: 90 days
   - SendGrid API key: 90 days
   - Slack webhook URL: 180 days
   - Stripe API key: 90 days
   - CI tokens: 180 days
   - Test keys: Weekly regeneration

6. **Code review checklist**
   - No hardcoded secrets in PRs
   - All credentials reference from appropriate tier
   - .env.example files only contain placeholders
