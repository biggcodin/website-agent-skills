# Dependency audit evidence — storefront-web (snapshot 2026-02-12)

## Inventory (`npm ls --all`, run 2026-02-12)

- Direct dependencies: 7 runtime + 2 dev
- Transitive packages: 412
- Duplicated versions in tree: 2 (postcss 7.0.39 + 8.4.38; chalk 4.1.2 + 5.3.0)
- Lockfile: package-lock.json last regenerated 2026-01-03

## Last release / maintenance status (npm registry, checked 2026-02-12)

| Package             | Last release | Status                                            |
|---------------------|--------------|---------------------------------------------------|
| express             | 2025-12-01   | active                                            |
| moment-business-days| 2022-03-14   | dormant; pulls moment + lodash transitively       |
| image-sharp-magic   | 2026-01-20   | active; license GPL-3.0                           |
| old-soap-client     | 2024-10-02   | 16 months stale; 23 open untriaged bugs; v2 and v3 shipped upstream in 2025 |
| lodash.merge        | 2025-08-14   | active                                            |
| string-left-pad     | 2022-08-30   | dormant                                           |
| fancy-widgets       | 2026-02-01   | active                                            |
| test-data-factory   | 2023-11-05   | dormant                                           |
| eslint              | 2026-01-28   | active                                            |

## `npm audit` (2026-02-12)

```
xml-crypto  <2.1.1
severity: high
title: signature wrapping key confusion
fix available: xml-crypto@2.1.1
via old-soap-client@1.4.0 → soap-core@0.9.4 → xml-crypto@1.2.0
```

No fix for xml-crypto is reachable inside the old-soap-client 1.x line.

## Usage (grep across src/)

- moment-business-days: 1 import — src/utils/formatDate.ts (holiday-aware
  date formatting only; the used surface is one call per date)
- string-left-pad: 1 import — src/legacy/receiptPrinter.ts (one pad call)
- image-sharp-magic: 3 imports — src/images/{resize,thumb,watermark}.ts
  (runtime image pipeline, linked into served pages)
- old-soap-client: 4 imports — src/integrations/erp/* (business-critical
  ERP sync)
- lodash.merge: 12 imports
- fancy-widgets: 5 imports
- test-data-factory: depcheck reports unused; grep finds zero imports
- express: 41 imports (every route file)

## Lockfile note (devops, 2026-02-11)

fancy-widgets was added 2026-02-05 on a hotfix branch with `"latest"` in
package.json; package-lock.json was NOT updated in that PR. CI resolves
it fresh on every build, so builds are currently not reproducible.
