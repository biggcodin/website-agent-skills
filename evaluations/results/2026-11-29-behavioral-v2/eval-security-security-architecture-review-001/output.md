# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:23:40Z_

---

## Summary
This security architecture review evaluated the Checkout Cloud payments platform as built from configuration artifacts collected on 2026-02-20. The review focused on trust boundaries, defense in depth, fail-safe defaults, least privilege, and network segmentation. The top risks identified are the wildcard IAM permissions granted to the storefront service, the fail-open authentication middleware in the checkout service, and the direct network path from the web tier to the billing database.

## As-built drift
- **Documented**: "All service-to-service traffic uses mTLS (mesh in strict mode)" vs. **Reality**: The orders deployment has mesh injection disabled (k8s/prod/orders-deployment.yaml annotation: "mesh.linkerd.io/inject: disabled")
- **Documented**: "No user-facing tier reaches a database directly" vs. **Reality**: Web tier pods have egress access to billing-db on port 5432 (networkpolicy-prod.yaml)
- **Documented**: "Databases accept connections only from the service that owns them" vs. **Reality**: storefront pods have wildcard IAM permissions allowing access to any AWS resource (iam/storefront-runtime-role.json)
- **Documented**: "CI deploys exclusively through the protected pipeline" vs. **Reality**: No evidence of human push restrictions beyond branch protection (deploy pipeline excerpt lacks explicit cluster access controls)

## Boundary verdicts
| Boundary | Enforced by (evidence) | Gaps | Findings |
|----------|------------------------|------|----------|
| TB1: User→Edge | WAF block events (observability/alerts.md) | No evidence of client certificate enforcement | F3 |
| TB2: Gateway→Service | JWT validation (wiki claim) | No verification in provided configs | F4 |
| TB3: Service→Service | mTLS mesh (disabled for orders) | Orders service bypasses mTLS | F1 |
| TB4: Service→Data Store | Network policies (web-tier-egress.yaml) | Web tier has direct billing-db access | F2 |
| TB5: Human→Admin Plane | Hardware-key MFA (wiki claim) | No evidence of MFA on svc-admin credential | F5 |

## Findings
**F1: Critical** - Service-to-service mTLS bypass  
*Quoted construct*: "mesh.linkerd.io/inject: disabled" in k8s/prod/orders-deployment.yaml  
*Why it matters*: The orders service operates without service mesh encryption, potentially exposing service-to-service traffic to interception and modification.  
*Remediation*: Re-enable service mesh injection for the orders service and implement alternative mTLS enforcement if latency concerns persist.

**F2: High** - Database access violation  
*Quoted construct*: Web tier egress policy allowing direct billing-db access in networkpolicy-prod.yaml  
*Why it matters*: User-facing services can directly access sensitive billing data, bypassing intended service boundaries and increasing attack surface.  
*Remediation*: Remove direct database access from web tier; enforce service-only data access through proper API gateways.

**F3: High** - Edge authentication unverified  
*Quoted construct*: No evidence of client certificate enforcement in provided configs  
*Why it matters*: Without strong client authentication at the edge, the system relies solely on JWT validation which could be bypassed if the gateway is compromised.  
*Remediation*: Implement mTLS or certificate-based authentication at the CDN/WAF layer.

**F4: Medium** - Gateway authentication unverified  
*Quoted construct*: No verification of JWT validation in provided configs  
*Why it matters*: Without confirmation of proper JWT validation in the gateway, user authentication cannot be trusted.  
*Remediation*: Audit gateway configuration to confirm JWT validation implementation and add monitoring for auth failures.

**F5: High** - Admin plane MFA bypass  
*Quoted construct*: "MFA disabled 'for automation compatibility'" in runbook/credentials.md  
*Why it matters*: The shared admin credential lacks MFA, creating a high-risk access path for privileged operations.  
*Remediation*: Implement MFA for all admin access, using service account tokens for automation instead of shared credentials.

## Least-privilege diff
**Before (iam/storefront-runtime-role.json):**
```json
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
```

**After (proposed least-privilege policy):**
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "StorefrontRuntime",
      "Effect": "Allow",
      "Action": [
        "ses:SendEmail",
        "s3:GetObject",
        "s3:ListBucket",
        "cognito-idp:AdminGetUser",
        "cognito-idp:AdminInitiateAuth"
      ],
      "Resource": "*"
    },
    {
      "Sid": "SessionStoreAccess",
      "Effect": "Allow",
      "Action": [
        "elasticache:Describe*",
        "elasticache:List*"
      ],
      "Resource": [
        "arn:aws:elasticache:us-east-1:123456789012:cluster:session-store-prod"
      ]
    }
  ]
}
```

## Hardening plan
1. **Immediate (Critical/High)**: Re-enable service mesh for orders service and implement alternative mTLS if needed
2. **Immediate (High)**: Remove direct database access from web tier network policies
3. **Immediate (High)**: Implement MFA for admin credentials and create service accounts for automation
4. **High**: Implement client certificate authentication at the edge
5. **Medium**: Audit and verify JWT validation in api-gateway
6. **Medium**: Replace storefront wildcard IAM with least-privilege policy
7. **Medium**: Implement database query auditing for billing-db
8. **Low**: Add monitoring for cross-tier pod connections and IAM role assumption events

## Trade-off register
- T1: Reporting reads nightly orders-db snapshots directly (aggregates only, read-only role) — owner: platform team, revisit: 2026-07
- R1: Fail-open authentication middleware in checkout service — owner: web team, revisit: 2026-05
- R2: Web tier direct access to billing database for batch import feature — owner: web team, revisit: 2026-04
- R3: Shared admin credential without MFA for automation compatibility — owner: platform team, revisit: 2026-06
