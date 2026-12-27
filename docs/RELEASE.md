# Release verification

The first release is planned as 0.1.0. The live gallery is independent of any package publication.

## Candidate contents

- 202 individual ES-module custom elements and one umbrella package.
- 614 original embedded WebP layers; optional short contact sound effects.
- No runtime dependencies or external asset fetches.
- One public main branch; source, independent demos, accessibility and usage documentation.

## Required checks

| Gate | Evidence |
| --- | --- |
| Source validation | `node tests/check.mjs` |
| Browser syntax | `node --check tests/browser.mjs` |
| Interaction QA | Successful existing CI across 930, 390 and 320 px, each with standard and reduced motion |
| Hosted gallery | Successful GitHub Actions Pages deployment, actual 202/202 gallery count |
| Archive integrity | `node scripts/pack-local.mjs local-archives`, including SHA-256 manifests and exact source bytes |
| Clean install | Successful `node scripts/verify-install.mjs local-archives` in an authorized package-manager environment |
| Release and registry | Immutable v0.1.0 release, all 203 package versions independently checked against actual registry records |

An archive integrity pass is not a clean installation pass. A successful Pages deployment is not a release or registry publication. Do not advertise an install command as available until its specific package and version exist.

The root source manifest remains private to prevent accidental registry publication. The generated archive manifests identify the intended GitHub Packages registry.
