# ============================================================
# As-built configuration excerpts (pulled 2026-02-20 by the
# platform team; this is the deployed truth, not the wiki)
# ============================================================

# --- networkpolicy-prod.yaml ---------------------------------
# Egress policy applied to user-facing web tier pods
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: web-tier-egress
  namespace: prod
spec:
  podSelector:
    matchLabels:
      tier: web            # storefront + checkout pods
  policyTypes: ["Egress"]
  egress:
    - to:
        - podSelector:
            matchLabels:
              app: api-gateway
      ports:
        - port: 443
    - to:                  # added 2025-11 for the "fast path" batch import
        - podSelector:     # feature; never revisited
            matchLabels:
              app: billing-db
      ports:
        - port: 5432

# --- iam/storefront-runtime-role.json ------------------------
# Role assumed by storefront pods (confirmed via role binding audit)
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "StorefrontRuntime",
      "Effect": "Allow",
      "Action": "*",
      "Resource": "*"
    }
  ]
}

# --- k8s/prod/checkout-deployment.yaml (env excerpt) ----------
env:
  - name: AUTH_MIDDLEWARE_URL
    value: http://policy-engine.prod:8085/verify
  - name: AUTH_FAIL_MODE
    value: "open"          # set after the 2025-11 policy-engine outage;
                           # checkout stays purchasable if verification fails
  - name: SESSION_TTL
    value: "3600"

# --- k8s/prod/orders-deployment.yaml (annotations excerpt) ----
metadata:
  annotations:
    mesh.linkerd.io/inject: "disabled"   # removed 2025-09 after gRPC
                                         # latency complaints (ticket #4412)

# --- runbook/credentials.md (excerpt, 2026-02) ----------------
# - svc-admin@example.com: shared admin credential mounted by
#   billing-cron and reporting-cron jobs; two engineers also hold it
#   for break-glass. MFA disabled "for automation compatibility".
# - billing-db application user: billing_app — superuser on billing-db.
# - orders-db application user: orders_app — owner of orders-db.
# - reporting-db application user: reporting_ro — read-only on
#   orders-db (nightly snapshot job; existing trade-off T1).

# --- observability/alerts.md (excerpt, 2026-02) ---------------
# Audited today:
#   - edge WAF block events
#   - api-gateway auth failures
#   - ops VPN login attempts
# Not covered:
#   - billing-db query audit (pgaudit planned, unscheduled)
#   - cross-tier pod DNS / connection logs
#   - IAM role assumption events

# --- deploy pipeline (excerpt, current) -----------------------
# github-runner assumes deploy-bot role scoped to namespace prod-deploy;
# protected branch + review required on main; no human cluster push.
