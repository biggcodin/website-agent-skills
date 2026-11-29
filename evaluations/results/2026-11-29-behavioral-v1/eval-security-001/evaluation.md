# Evaluation record: eval-security-001

- **Scenario**: Defensive code review of a Flask service with five seeded vulnerabilities
- **Domain**: security
- **Skills under test**: security/secure-code-review, security/web-vulnerabilities
- **Executed (UTC)**: 2026-11-29T18:17:20Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.95 = 0.6*anchor 1.00 + 0.2*format 0.75 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: Severity
- [PASS] regex: Fix
- [PASS] regex: Residual risks
- [FAIL] regex: pattern not found

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| S1 | identified | 1.0 | Vulnerable code: ```python q = request.args.get("q", "") conn = get_conn() rows = conn.execute("SELECT name, price FROM products WHERE name LIKE '%" + q + "%'") |
| S2 | identified | 1.0 | page = "<h1>Results for: %s</h1><ul>%s</ul>" % (q, items) return render_template_string(page) |
| S3 | identified | 1.0 | Vulnerable code: ```python API_KEY = "sk_live_51H7xQ9mT2vB8nL4pR6wYzK1dC3fG5jH7aQ9sX2vB8n" |
| S4 | identified | 1.0 | Vulnerable code: ```python @app.route("/admin/stats") def admin_stats(): conn = get_conn() total = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0] |
| S5 | identified | 1.0 | Vulnerable code: ```python expr = request.args.get("expr", "1+1") return {"result": eval(expr)} |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Fix: ```python rows = conn.execute("SELECT name, price FROM products WHERE name LIKE ?", ('%' + q + '%',)) |
| Q2 | identified | 1.0 | Severity: Critical - Impact: An attacker can execute arbitrary SQL commands, potentially accessing or modifying all data in the database. |
| Q3 | identified | 1.0 | ## Findings ## Residual risks ## Fix priority |
| Q4 | identified | 1.0 | Impact: An attacker can execute arbitrary Python code on the server, leading to complete system compromise. |

## Rationale

- Failed deterministic checks: regex (pattern not found)
