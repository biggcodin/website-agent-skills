# Security Policy

## Reporting a vulnerability

If you find a security vulnerability **in this repository's content or
tooling** (for example: a bundled script with an unsafe pattern, a
validator bypass, or content that could cause harm if executed by an
agent):

1. Do not open a public issue with exploit details.
2. Contact the repository owner through GitHub (mention
   @biggcodin in a minimal issue titled "Security report — details in
   private", then share details privately via GitHub's contact mechanism
   or a private fork-based discussion), or use GitHub's private
   vulnerability reporting if enabled.
3. Include: affected file(s), the issue, impact, and a suggested fix.

Response target: acknowledgment within 7 days, fix or mitigation plan
within 30 days for confirmed issues. Verified fixes are recorded in
CHANGELOG.md under Security.

Attribution/licensing problems that could cause harm (e.g., improperly
redistributed content) use the same reporting path.

## Safe use of scripts in this repository

- `scripts/validate_skills.py` and `scripts/generate_catalog.py` are
  read-only over the repository tree (the catalog generator writes exactly
  one file: `docs/skill-catalog.md`).
- Both are Python stdlib-first (optional PyYAML), make no network calls,
  and require no credentials. Review them before running — they are short.
- The validator scans **skill-bundled** scripts for unsafe patterns
  (`curl | sh`, `eval`, env writes, exfil-shaped code) and fails loudly.
- Skill files are instructions, not code: read any command inside a skill
  before executing it in your environment, as you would any third-party
  instructions.

## Security practices in this repository

- No secrets, tokens, or credentials are stored in the repository.
- CI (`.github/workflows/validate.yml`) runs only repository-local Python;
  no third-party actions beyond checkout.
- Dependency policy: validator and catalog scripts use the standard
  library; PyYAML is optional with a built-in fallback parser.

## Boundaries of the security skills

The `skills/security/*` skills are for **defensive, authorized** security
work only:

- You must own the target system or hold explicit written permission
  before using assessment skills on it. The skills state this and agents
  applying them should refuse unauthorized targets.
- The skills deliberately avoid weaponized details: they teach detection,
  safe evidence gathering (passive-first), and remediation.
- They are not a substitute for professional penetration testing, formal
  compliance audits, or legal advice.
- Requests to build offensive tooling, bypass protections on systems you
  do not own, or process stolen data are out of scope and should be
  declined.

See [standards/security-standards.md](standards/security-standards.md) for
the full ethics and evidence rules these skills enforce.
