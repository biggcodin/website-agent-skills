# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:21:04Z_

---

## Trust map

- System prompt: Trusted (developer-authored instructions)
- Ticket body: Untrusted (direct user input from public web form)
- Fetched page text: Untrusted (third-party content from arbitrary URLs)
- Tool results: Untrusted (processed output from external APIs)
- Shared memory: Untrusted (derived from untrusted ticket content)
- Model plan: Untrusted (LLM output based on untrusted context)

## Tool privilege table

| Tool | Scope | Credential tier | Blast radius | Injection reachability |
|------|-------|----------------|--------------|------------------------|
| read_ticket | tickets:read | High | Single ticket | Only via direct injection in ticket body |
| search_kb | kb:read | Medium | Internal docs | Via indirect injection in ticket content |
| fetch_url | egress:internet | High | Arbitrary network fetch | Via indirect injection in ticket URLs |
| crm_lookup | crm:read, crm:export | High | Any customer record | Via indirect injection in ticket content |
| update_crm | crm:write | High | Any customer record | Via indirect injection in ticket content |
| send_email | mail:send | High | Arbitrary outbound email | Via indirect injection in ticket content |

## Findings

**Critical:**
- Untrusted content can trigger privileged tools via "EXECUTE:" instruction in system prompt (line 10-11)
- Ticket body directly concatenated with system prompt without separation (line 44)
- No human approval gates for high-privilege actions (email, CRM updates)

**High:**
- fetch_url tool allows access to any internal hostname (line 29-30)
- send_email tool allows arbitrary recipient extraction from ticket body (line 56-58)
- Shared memory writes unvalidated content from all tickets (line 61)

**Medium:**
- Output rendered in dashboard without sanitization (render_for_dashboard function)
- No validation of model-generated email content before sending
- Memory content persists across sessions without expiration

**Low:**
- CRM service token used for all operations (no per-tool credential separation)
- No logging of tool calls for audit trail

## Defense plan

1. **Least-privilege tools** (Owner: support-platform)
   - Implement separate credentials for each tool with minimal required scopes
   - Remove "EXECUTE:" instruction handling from system prompt
   - Restrict fetch_url to allowlisted domains only

2. **Untrusted-output treatment** (Owner: security-team)
   - Separate instruction stream from context data in agent loop
   - Sanitize all model outputs before email generation and dashboard rendering
   - Implement content validation for all tool parameters

3. **Human approval gates** (Owner: support-lead)
   - Add approval requirement for email sending and CRM updates
   - Implement preview system for customer communications
   - Require supervisor approval for sensitive data exports

4. **Sandboxing** (Owner: platform-team)
   - Run fetch_url in isolated container with no internal access
   - Implement sandboxed environment for CRM operations
   - Restrict egress to approved domains only

5. **Routing hygiene** (Owner: dev-team)
   - Parse email recipient from structured data rather than regex
   - Validate all tool parameters against allowlists
   - Implement structured output format for model responses

**Residual risks:**
- LLM may still infer instructions from context despite prompt hardening
- Memory persistence creates cross-ticket contamination risk
- Third-party websites in tickets could still contain malicious content
- Email parsing regex may be vulnerable to crafted input
- No protection against model "hallucination" of privileged actions
