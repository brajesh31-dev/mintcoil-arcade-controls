# Verification strategy

The original source includes a static checker and a browser fixture suite. Their existence is not evidence that every current revision has passed.

| Gate | Exact purpose |
|---|---|
| `node tests/check.mjs` | Match catalogue, standalone tag files, export mappings, syntax, unique original WebPs and embedded bytes |
| `node --check tests/browser.mjs` | Parse fixture source only |
| GitHub Actions browser matrix | Widths 930/390/320 × standard/reduced motion |
| Archive byte validation | Compare installed/distributed paths to reviewed immutable JS, notices and manifest |
| Clean offline installation | Verify package specifier, exports and exact runtime content in isolated prefix |
| Pages | Verify actual gallery and per-control entry points from deployed commit |

The source check expects 202 controls and all catalogue artwork layer hashes to be distinct. There are 614 embedded layers and one additional gallery hero. The first source inspection also records original runtime and image digests, including explicit side-effect boundaries.

## Meaningful interaction checks

- Shell Hatch Switch: keyboard toggle, reversal during transition, native form value and independently reset instances.
- Gantry Picker: cancel a pending transfer without changing committed selection; commit only on delivery.
- Band Range: prevent lower/upper crossing using native alternate input.
- Text Budget: count the actual text and expose validity rather than visually truncating.
- Final Proof: editing invalidates a confirmed snapshot; no external workflow.
- Drawer Save: test a synthetic unique storage key in an isolated context and verify explicit save/restore, not accidental persistence.
- Copy Stamp, exports and file controls: mock browser boundaries or use authorized synthetic isolated fixtures. Do not actually use a user's clipboard, private files or downloads. Keep sounds off and avoid audio playback.

Historical successful Pages/CI and live gallery are already reported; fresh final gates are separate. Public npm submission is not performed. See [release checklist](RELEASE.md) and [accessibility](ACCESSIBILITY.md).
