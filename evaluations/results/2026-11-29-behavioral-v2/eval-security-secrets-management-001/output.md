# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:22:04Z_

---

## Triage

| Secret Name | Location | Class | Severity | Target Tier |
|-------------|----------|-------|----------|-------------|
| AWS_ACCESS_KEY_ID | src/config.py | confirmed-live | Critical | Secret manager/vault |
| AWS_SECRET_ACCESS_KEY | src/config.py | confirmed-live | Critical | Secret manager/vault |
| DATABASE_URL | src/config.py | confirmed-live | Critical | Secret manager/vault |
| SENDGRID_API_KEY | src/config.py | confirmed-live | Critical | Secret manager/vault |
| SLACK_WEBHOOK_URL | src/config.py | confirmed-live | Medium | Secret manager/vault |
| STRIPE_API_KEY | src/config.py | confirmed-live | Critical | Environment vars (runtime injected) |
| Stripe historical key | git history (commit 9f2c1e7) | historical | Critical | Secret manager/vault |
| API_KEY (SendGrid) | ci-deploy.yml | confirmed-live | Critical | CI secret store |
| DEPLOY_TOKEN | ci-deploy.yml (secrets) | confirmed-live | High | CI secret store |
| SLACK_WEBHOOK_URL | ci-deploy.yml (secrets) | confirmed-live | Medium | CI secret store |
| STRIPE_TEST_KEY | tests/fixtures.py | test-fixture | Low | N/A (test fixture) |

## Rotation plan (revoke-first)

1. **AWS credentials (AKIA...FAKE)**
   - Revoke immediately via AWS console
   - Create new IAM key with least privilege
   - Update deployment to use new credentials
   - Verify AWS access in production
   - Rewrite git history to remove old credentials

2. **Database credentials (Prod-FAKE-2024-not-a-real-pw)**
   - Revoke database user access
   - Create new database user with limited access
   - Update connection string in config
   - Verify database connectivity
   - Rewrite git history

3. **SendGrid API key (SG.***FAKE)**
   - Revoke via SendGrid dashboard
   - Generate new API key with only necessary permissions
   - Update config and CI deploy workflow
   - Verify email functionality
   - Rewrite git history

4. **Slack webhook URL (hooks.slack.com/.../FAKEfake)**
   - Revoke webhook in Slack
   - Create new webhook with limited channel access
   - Update config and CI workflow
   - Verify notifications
   - Rewrite git history

5. **Stripe API key (sk_live_***KE)**
   - Revoke via Stripe dashboard
   - Generate new live API key with restricted permissions
   - Update deployment to use new key from environment
   - Verify payment processing
   - Rewrite git history for historical key

6. **CI/CD tokens (DEPLOY_TOKEN, API_KEY)**
   - Revoke current tokens in GitHub secrets
   - Generate new tokens with minimal necessary scope
   - Update workflow to use new tokens
   - Verify deployment pipeline
   - No history rewrite needed

## Storage tier decisions

| Credential | Current Location | Target Tier | Rationale |
|------------|------------------|-------------|-----------|
| AWS credentials | src/config.py | Secret manager/vault | High-value cloud credentials with broad access |
| Database credentials | src/config.py | Secret manager/vault | Production database access |
| SendGrid API key | src/config.yml | Secret manager/vault | Third-party service with email access |
| Slack webhook | src/config.py | Secret manager/vault | Internal communication channel |
| Stripe API key | Environment variable | Environment vars (runtime) | Already properly tiered, just needs to stay out of code |
| CI deploy token | GitHub secrets | CI secret store | Pipeline-specific credential |
| Test fixtures | tests/fixtures.py | N/A | Test-only credentials with no real access |

.env.example pattern to enforce:
```ini
# AWS credentials (managed via vault)
AWS_ACCESS_KEY_ID=placeholder
AWS_SECRET_ACCESS_KEY=placeholder

# Database connection (managed via vault)
DATABASE_URL=postgresql://user:password@host:port/dbname

# Third-party services (managed via vault)
SENDGRID_API_KEY=placeholder
SLACK_WEBHOOK_URL=https://hooks.slack.com/services/...

# Stripe API key (injected at runtime)
STRIPE_API_KEY=placeholder
```

## CI/CD hygiene fixes

1. **Hardcoded API_KEY in deploy.yml**
   - Remove hardcoded value and reference GitHub secrets instead
   - Change `env: API_KEY: "SG.***FAKE"` to use `${{ secrets.SENDGRID_API_KEY }}`

2. **Fork PR access to secrets**
   - Add permissions block to restrict fork PRs from accessing secrets
   ```yaml
   permissions:
     contents: read
     pull-requests: write
     # Remove default secret access for fork PRs
   ```

3. **Secret masking in logs**
   - Add `mask:` directives for all secrets in workflow YAML
   - Ensure `set -x` is disabled in deploy scripts to prevent command logging

4. **Secret scope limitation**
   - Create separate jobs for deployment and testing
   - Only deploy job should have access to DEPLOY_TOKEN
   - Only smoke test job should have access to SLACK_WEBHOOK_URL

## Prevention

1. **Pre-commit and CI scanner**
   - Add gitleaks to pre-commit hooks with fail-on-findings
   - Add GitHub Action step in CI to run gitleaks and fail on confirmed secrets
   - Commit allowlist for test fixtures:
     ```yaml
     allowlist:
       - file: tests/fixtures.py
         regex: 'STRIPE_TEST_KEY = "test_.*_0000"'
     ```

2. **Secret linting in code review**
   - Require PRs to pass secret scanning before merge
   - Add secret hygiene checklist to code review process

3. **Dead-secret hunt**
   - Quarterly audit of credentials in vault with unused credentials flagged
   - Implement automated detection of credentials not referenced in deployment configs

4. **Rotation cadence**
   - AWS credentials: 90 days
   - Database credentials: 90 days
   - SendGrid API key: 180 days
   - Slack webhook: 180 days
   - Stripe API key: 90 days
   - CI tokens: 180 days or on personnel changes

5. **Documentation**
   - Update README with secret hygiene requirements
   - Create runbook for each credential class with rotation procedures
   - Document incident response process for future leaks
