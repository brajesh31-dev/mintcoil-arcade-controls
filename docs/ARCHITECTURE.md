# Architecture

## Source boundaries

```text
catalog.js          metadata and registered tag mapping
controls/*.js      standalone ES modules, embedded WebP layers
assets/*.webp      exact source artwork and gallery hero
index.html         catalogue shell
gallery.js/css     catalogue presentation and filters
demo.html          one-control host form, selected by query
tests/check.mjs    static source and embedded artwork checks
tests/browser.mjs  interaction fixture recipes
scripts/           local archive/install utilities
```

Each control is a self-contained module rather than an import graph. The host loads only the matching module and creates the registered tag. Shadow DOM isolates internal markup and style. Form-associated components use ElementInternals to expose meaningful native form values and validity. Read the per-component [API](API.md), not a hypothetical generic interface.

```mermaid
sequenceDiagram
  participant Host
  participant Control
  participant Native as Native form
  Host->>Control: Assign permitted property
  Control->>Control: Normalize and synchronize
  Control->>Native: Update form state
  Note over Control: User action may emit an input/change event
  Native-->>Host: FormData snapshot when requested
```

## Host and state ownership

Control state belongs to the individual instance. Do not derive data by reading a decorative label or internal animation. Programmatic property assignment may update visible state without emitting a user event; the host must update its own dependent views instead of relying on synthetic user events. Use explicit state methods when documented.

The catalogue maps a query parameter to a known item before importing its file. It does not import arbitrary user-provided URL paths. The demo form suppresses submission and refreshes its value output after input/change/ready or reset. Password output is masked only at presentation.

The archive model is separate from source layout. Exact embedded artwork remains inside the standalone JS. Minimal package manifests must not inherit the root source allowlist, scripts or developer dependencies. See [distribution](DISTRIBUTION.md).
