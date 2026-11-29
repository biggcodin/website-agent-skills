# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:01:11Z_

---

## Inventory snapshot (2026-02-12)
Direct dependencies: 9 (7 runtime + 2 dev) | Transitive packages: 412 | Duplicated versions: 2 (postcss 7.0.39 + 8.4.38; chalk 4.1.2 + 5.3.0) | Date: 2026-02-12. First audit for storefront-web.

## Risk scores
express@^4.18.2 — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 0/2 → Total 0/10 — Keep
moment-business-days@^1.5.0 — Maint 2/2 · CVE 0/2 · Transitive 1/2 · License 0/2 · Usage 1/2 → Total 4/10 — Replace with stdlib
image-sharp-magic@^3.2.1 — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 2/2 · Usage 0/2 → Total 2/10 — Replace with MIT alternative
old-soap-client@^1.4.0 — Maint 2/2 · CVE 2/2 · Transitive 1/2 · License 0/2 · Usage 0/2 → Total 5/10 — Upgrade now
lodash.merge@^4.17.21 — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 0/2 → Total 0/10 — Keep
string-left-pad@^1.0.3 — Maint 2/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 1/2 → Total 3/10 — Replace with stdlib
fancy-widgets@latest — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 0/2 → Total 0/10 — Pin to specific version
test-data-factory@^0.9.0 — Maint 2/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 2/2 → Total 4/10 — Remove after verification
eslint@^8.57.0 — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 0/2 → Total 0/10 — Keep

## Removal candidates
test-data-factory@^0.9.0 — Evidence: depcheck reports unused; grep finds zero imports in src/. Verification: Remove from package.json, run build and test suite to confirm no breakage.

## Upgrade ladder
old-soap-client v1 → v2 → v3 ladder:
- Rung 1 (v1 → v2): Upgrade to old-soap-client@^2.0.0. Review migration guide for API changes. Update src/integrations/erp/* call sites. Add adapter layer for breaking changes. Run full test suite, especially ERP sync integration tests. Merge only when green.
- Rung 2 (v2 → v3): After v2 is stable, upgrade to old-soap-client@^3.0.0. Review new migration guide. Update any remaining deprecated call sites. Verify xml-crypto vulnerability is resolved. Run full test suite. Merge only when green.
- Note: If v2 or v3 lacks security patches, pin a patched transitive version as last resort.

## License and lockfile findings
License: image-sharp-magic@^3.2.1 uses GPL-3.0 license which is not in the allowlist. Replace with a MIT-licensed alternative for the image processing pipeline.
Lockfile: fancy-widgets@latest in package.json without corresponding package-lock.json update makes builds non-reproducible. Pin to specific version (e.g., fancy-widgets@^1.2.3) and regenerate lockfile in the same PR.
