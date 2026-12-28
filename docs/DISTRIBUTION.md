# Original-code distribution boundary

The source manifest is private and includes gallery assets for development. It must not be published directly. The first intended edition contains 202 individual packages and one umbrella. Candidate builds and independent offline installs have been verified separately across GitHub Packages (203) and offline npm-ready organization/personal namespaces (406), 609 total; verification and publication remain distinct.

## Minimal archive

| Included | Excluded |
|---|---|
| Exact original control JS with embedded original WebP | Loose WebP files and the hero |
| Applicable license and original NOTICE | Gallery HTML, gallery JS/CSS, catalogue host |
| Minimal reviewed package manifest | Dev dependencies, test fixtures, install lifecycle scripts |
| Reviewed package documentation | Private data, unrelated media, third-party art |

Embedded original art is integral to the reviewed module; byte-matched WebPs are not a separate dependency. The source notice declares author-owned originals. Matching hashes verifies integrity rather than independently establishing copyright. Preserve applicable rights and attribution.

```mermaid
flowchart TD
  A[Audited original source] --> B[Minimal individual and umbrella candidates]
  B --> C[Exact allowlist / digests]
  C --> D[Offline clean install]
  D --> E[Authorized GitHub registry and release]
  E --> F[Verify actual registry version and attachment bytes]
  D --> G[Offline npm-ready inventory only]
```

The legacy local packing script uses the broad root file list for its umbrella. Treat it as source-development history, not evidence of the newly narrowed archive. The final publisher must verify the actual minimal manifest and tarball contents, root exports, no scripts/dependencies, and exact source bytes before any release. Do not publish a package under an already occupied version unless exact immutable bytes are verified.

No release, registry version or public npm submission is implied by this plan. See [release gates](RELEASE.md).


See [verified archive inventory](STAGING-INVENTORY.md) for all 609 exact candidates and [artwork rights and provenance](RIGHTS.md). No public registry publication or npm staging is claimed.
