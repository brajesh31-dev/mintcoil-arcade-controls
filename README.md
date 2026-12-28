# Mintcoil Arcade Controls

**Small machines, real controls.** A dependency-free collection of original capsule-arcade objects, articulated toy artwork and genuine native Web Component state.

![Original Mintcoil Arcade workshop illustration](assets/arcade-hero.webp)

[Open the live gallery](https://brajesh31-dev.github.io/mintcoil-arcade-controls/) · [Installation](docs/INSTALL.md) · [API](docs/API.md) · [Accessibility](docs/ACCESSIBILITY.md) · [Support](SUPPORT.md)

## Contents

- [What's available](#whats-available)
- [Interaction families](#interaction-families)
- [Start with a single control](#start-with-a-single-control)
- [Design and architecture](#design-and-architecture)
- [Safety and privacy](#safety-and-privacy)
- [Component directory](#component-directory)
- [Verification and distribution](#verification-and-distribution)

## What's available

| Evidence | Status |
|---|---|
| Implemented standalone controls | 202 of 202 in the audited source |
| Original embedded WebP layers | 614, byte-matched to local source artwork; one additional gallery hero |
| Gallery | Existing GitHub Pages deployment and full catalogue verified |
| Runtime dependencies | None; each control is independently registered from its own module |
| Optional contact effects | 65 controls contain opt-in nonmusical procedural effects; no playback in this audit |
| Package inventory | 202 individual plus one umbrella candidate, not evidence of publication |
| Public npm | Preparation only; no new submission or availability claim |

The repository is not a collection of static cards. A shell, rail, latch, wheel or press is the visible input or feedback mechanism, and the resulting state belongs to a real component. No required remote artwork, audio recording, framework or backend.

## Interaction families

| Family | Controls | Examples and actual purpose |
|---|---:|---|
| Switches | 2 | Shell Hatch Switch, native form toggle with physically separating shell and toy |
| Selection | 32 | Gantry Picker commits a selected toy only after delivery; cancelled transfer preserves selection |
| Actions | 18 | Proof Press marks and revokes a local approval, not an external workflow |
| Progress | 2 | Rail Hatch Progress renders caller-owned progress, never fabricated background work |
| Navigation | 16 | Carousel Tabs changes real semantic panel; Ticket Pagination changes bounded page index |
| Input | 130 | Band Range bounds a real interval; Stamp Field edits local text; Gradient Lens changes real CSS |
| Feedback | 2 | Check the full catalogue for the actual state contract instead of inferring it from artwork |

## Start with a single control

Use the [standalone gallery demo](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-shell-switch) and its source link. Copy the exact local module into your application; no art directory is needed because its layers are already embedded.

```html
<form id="arcade">
  <mintcoil-shell-switch name="hatch"></mintcoil-shell-switch>
  <button type="reset">Reset</button>
</form>
<output id="result"></output>
<script type="module">
  import './mintcoil-shell-switch.js';
  const form = document.querySelector('#arcade');
  const hatch = form.querySelector('mintcoil-shell-switch');
  const result = document.querySelector('#result');
  const render = () => {
    result.textContent = String(new FormData(form).get('hatch'));
  };
  hatch.addEventListener('change', render);
  form.addEventListener('reset', () => setTimeout(render, 0));
  render();
</script>
```

The example uses only local form state and does not submit the form to a server. Avoid declaring the same custom element twice from separately copied bundle paths. See [integration](docs/INTEGRATION.md) for lifecycle and host event handling.

## Design and architecture

![Original shell-switch artwork layer](assets/switch-toy.webp)
![Original gantry cabinet layer](assets/gantry-cabinet.webp)

```mermaid
flowchart LR
  H[Host app / native form] --> E[One registered custom element]
  U[Pointer or keyboard] --> E
  E --> S[Normalized local state]
  S --> F[ElementInternals form value]
  S --> V[Independent artwork and motion]
  E --> C[Input or change event where defined]
```

Motion follows state, not the reverse. The Gantry Picker's pending transfer is explicitly different from a committed selection. The Shell Hatch Switch uses an articulated physical sequence and reverse motion; native keyboard input and reduced-motion paths still reach the same intended state. Artwork is decorative unless its controls are interactive, in which case the actual button or input must retain its accessible name. Read [the design system](DESIGN.md), [architecture](docs/ARCHITECTURE.md) and [motion catalogue](docs/MOTION.md).

## Safety and privacy

The demo form prevents ordinary submission, displays form values locally and masks its practice-password output. Masking is presentation only: a host script and FormData can still read the actual value. Never enter credentials, private addresses or real records in samples. File selection reads only the local data specified by the component; explicit export and clipboard controls have real browser effects and require deliberate user action. Drawer Save persists local values under a configurable key; localStorage is not encrypted and its default key is shared. A host-supplied Refresh Crank loader can have effects beyond Mintcoil's local default. See [privacy](docs/PRIVACY.md) and [security](SECURITY.md).

## Component directory

Package names below are **planned coordinates**, not claims of registry availability. Every row links to the exact original runtime and its standalone live preview. The [API catalogue](docs/API.md) documents actual values, setters and getters.

| Control | Family | Source | Conditional package coordinate |
|---|---|---|---|
| [Shell Hatch Switch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-shell-switch) | Switches | [module](controls/mintcoil-shell-switch.js) | `@brajesh31-dev/mintcoil-shell-switch@0.1.0` |
| [Gantry Picker](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-gantry-picker) | Selection | [module](controls/mintcoil-gantry-picker.js) | `@brajesh31-dev/mintcoil-gantry-picker@0.1.0` |
| [Coil Charge Launcher](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-coil-launcher) | Actions | [module](controls/mintcoil-coil-launcher.js) | `@brajesh31-dev/mintcoil-coil-launcher@0.1.0` |
| [Intake Capsule](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-intake-capsule) | Actions | [module](controls/mintcoil-intake-capsule.js) | `@brajesh31-dev/mintcoil-intake-capsule@0.1.0` |
| [Rail Hatch Progress](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-rail-progress) | Progress | [module](controls/mintcoil-rail-progress.js) | `@brajesh31-dev/mintcoil-rail-progress@0.1.0` |
| [Prize Dial Rating](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-prize-dial-rating) | Selection | [module](controls/mintcoil-prize-dial-rating.js) | `@brajesh31-dev/mintcoil-prize-dial-rating@0.1.0` |
| [Token Stepper](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-token-stepper) | Selection | [module](controls/mintcoil-token-stepper.js) | `@brajesh31-dev/mintcoil-token-stepper@0.1.0` |
| [Carousel Tabs](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-carousel-tabs) | Navigation | [module](controls/mintcoil-carousel-tabs.js) | `@brajesh31-dev/mintcoil-carousel-tabs@0.1.0` |
| [Detent Volume](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-detent-volume) | Selection | [module](controls/mintcoil-detent-volume.js) | `@brajesh31-dev/mintcoil-detent-volume@0.1.0` |
| [Capsule Band Range](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-band-range) | Selection | [module](controls/mintcoil-band-range.js) | `@brajesh31-dev/mintcoil-band-range@0.1.0` |
| [Basket Check](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-basket-check) | Selection | [module](controls/mintcoil-basket-check.js) | `@brajesh31-dev/mintcoil-basket-check@0.1.0` |
| [Spring Stamp Field](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-stamp-field) | Input | [module](controls/mintcoil-stamp-field.js) | `@brajesh31-dev/mintcoil-stamp-field@0.1.0` |
| [Key Hold Lock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-key-hold) | Actions | [module](controls/mintcoil-key-hold.js) | `@brajesh31-dev/mintcoil-key-hold@0.1.0` |
| [Winding Timer](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-winding-timer) | Feedback | [module](controls/mintcoil-winding-timer.js) | `@brajesh31-dev/mintcoil-winding-timer@0.1.0` |
| [Ticket Search](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ticket-search) | Input | [module](controls/mintcoil-ticket-search.js) | `@brajesh31-dev/mintcoil-ticket-search@0.1.0` |
| [Prize Carousel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-prize-carousel) | Selection | [module](controls/mintcoil-prize-carousel.js) | `@brajesh31-dev/mintcoil-prize-carousel@0.1.0` |
| [Balance Allocation](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-balance-allocation) | Selection | [module](controls/mintcoil-balance-allocation.js) | `@brajesh31-dev/mintcoil-balance-allocation@0.1.0` |
| [Ticket Discard](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ticket-discard) | Actions | [module](controls/mintcoil-ticket-discard.js) | `@brajesh31-dev/mintcoil-ticket-discard@0.1.0` |
| [Token Dock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-token-dock) | Selection | [module](controls/mintcoil-token-dock.js) | `@brajesh31-dev/mintcoil-token-dock@0.1.0` |
| [Proof Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-proof-press) | Actions | [module](controls/mintcoil-proof-press.js) | `@brajesh31-dev/mintcoil-proof-press@0.1.0` |
| [Gear Sort](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-gear-sort) | Selection | [module](controls/mintcoil-gear-sort.js) | `@brajesh31-dev/mintcoil-gear-sort@0.1.0` |
| [Ticket Pagination](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ticket-pagination) | Navigation | [module](controls/mintcoil-ticket-pagination.js) | `@brajesh31-dev/mintcoil-ticket-pagination@0.1.0` |
| [Capsule Rack Filter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-capsule-filter) | Selection | [module](controls/mintcoil-capsule-filter.js) | `@brajesh31-dev/mintcoil-capsule-filter@0.1.0` |
| [Notice Flag](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-notice-flag) | Feedback | [module](controls/mintcoil-notice-flag.js) | `@brajesh31-dev/mintcoil-notice-flag@0.1.0` |
| [Inspection Loupe](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-inspection-loupe) | Selection | [module](controls/mintcoil-inspection-loupe.js) | `@brajesh31-dev/mintcoil-inspection-loupe@0.1.0` |
| [Capsule Hue](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-capsule-hue) | Selection | [module](controls/mintcoil-capsule-hue.js) | `@brajesh31-dev/mintcoil-capsule-hue@0.1.0` |
| [Ribbon Bookmark](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ribbon-bookmark) | Switches | [module](controls/mintcoil-ribbon-bookmark.js) | `@brajesh31-dev/mintcoil-ribbon-bookmark@0.1.0` |
| [Safe Password](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-safe-password) | Input | [module](controls/mintcoil-safe-password.js) | `@brajesh31-dev/mintcoil-safe-password@0.1.0` |
| [Marble Route](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-marble-route) | Selection | [module](controls/mintcoil-marble-route.js) | `@brajesh31-dev/mintcoil-marble-route@0.1.0` |
| [Clock Time](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-clock-time) | Input | [module](controls/mintcoil-clock-time.js) | `@brajesh31-dev/mintcoil-clock-time@0.1.0` |
| [Date Flip](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-date-flip) | Input | [module](controls/mintcoil-date-flip.js) | `@brajesh31-dev/mintcoil-date-flip@0.1.0` |
| [Spotlight Contrast](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-spotlight-contrast) | Selection | [module](controls/mintcoil-spotlight-contrast.js) | `@brajesh31-dev/mintcoil-spotlight-contrast@0.1.0` |
| [Receipt Export](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-receipt-export) | Actions | [module](controls/mintcoil-receipt-export.js) | `@brajesh31-dev/mintcoil-receipt-export@0.1.0` |
| [Mode Disc](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-mode-disc) | Selection | [module](controls/mintcoil-mode-disc.js) | `@brajesh31-dev/mintcoil-mode-disc@0.1.0` |
| [Access Cabinet](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-access-cabinet) | Selection | [module](controls/mintcoil-access-cabinet.js) | `@brajesh31-dev/mintcoil-access-cabinet@0.1.0` |
| [Weight Converter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-weight-converter) | Input | [module](controls/mintcoil-weight-converter.js) | `@brajesh31-dev/mintcoil-weight-converter@0.1.0` |
| [Disclosure Pod](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-disclosure-pod) | Navigation | [module](controls/mintcoil-disclosure-pod.js) | `@brajesh31-dev/mintcoil-disclosure-pod@0.1.0` |
| [Tag Punch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tag-punch) | Input | [module](controls/mintcoil-tag-punch.js) | `@brajesh31-dev/mintcoil-tag-punch@0.1.0` |
| [Rewind History](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-rewind-history) | Actions | [module](controls/mintcoil-rewind-history.js) | `@brajesh31-dev/mintcoil-rewind-history@0.1.0` |
| [Address Label](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-address-label) | Input | [module](controls/mintcoil-address-label.js) | `@brajesh31-dev/mintcoil-address-label@0.1.0` |
| [Compass Heading](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-compass-heading) | Selection | [module](controls/mintcoil-compass-heading.js) | `@brajesh31-dev/mintcoil-compass-heading@0.1.0` |
| [Shutter Reveal](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-shutter-reveal) | Selection | [module](controls/mintcoil-shutter-reveal.js) | `@brajesh31-dev/mintcoil-shutter-reveal@0.1.0` |
| [Tempo Pendulum](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tempo-pendulum) | Selection | [module](controls/mintcoil-tempo-pendulum.js) | `@brajesh31-dev/mintcoil-tempo-pendulum@0.1.0` |
| [Ticket Format](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ticket-format) | Input | [module](controls/mintcoil-ticket-format.js) | `@brajesh31-dev/mintcoil-ticket-format@0.1.0` |
| [Card Archive](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-card-archive) | Actions | [module](controls/mintcoil-card-archive.js) | `@brajesh31-dev/mintcoil-card-archive@0.1.0` |
| [Film Scrubber](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-film-scrubber) | Progress | [module](controls/mintcoil-film-scrubber.js) | `@brajesh31-dev/mintcoil-film-scrubber@0.1.0` |
| [Week Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-week-rack) | Selection | [module](controls/mintcoil-week-rack.js) | `@brajesh31-dev/mintcoil-week-rack@0.1.0` |
| [Priority Tower](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-priority-tower) | Selection | [module](controls/mintcoil-priority-tower.js) | `@brajesh31-dev/mintcoil-priority-tower@0.1.0` |
| [Die Shape](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-die-shape) | Selection | [module](controls/mintcoil-die-shape.js) | `@brajesh31-dev/mintcoil-die-shape@0.1.0` |
| [Refresh Crank](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-refresh-crank) | Actions | [module](controls/mintcoil-refresh-crank.js) | `@brajesh31-dev/mintcoil-refresh-crank@0.1.0` |
| [Drawer Save](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-drawer-save) | Actions | [module](controls/mintcoil-drawer-save.js) | `@brajesh31-dev/mintcoil-drawer-save@0.1.0` |
| [Digit Flip](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-digit-flip) | Input | [module](controls/mintcoil-digit-flip.js) | `@brajesh31-dev/mintcoil-digit-flip@0.1.0` |
| [Tape Length](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tape-length) | Selection | [module](controls/mintcoil-tape-length.js) | `@brajesh31-dev/mintcoil-tape-length@0.1.0` |
| [Joystick Vector](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-joystick-vector) | Selection | [module](controls/mintcoil-joystick-vector.js) | `@brajesh31-dev/mintcoil-joystick-vector@0.1.0` |
| [Photo Rotate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-photo-rotate) | Actions | [module](controls/mintcoil-photo-rotate.js) | `@brajesh31-dev/mintcoil-photo-rotate@0.1.0` |
| [Parcel Message](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-parcel-message) | Actions | [module](controls/mintcoil-parcel-message.js) | `@brajesh31-dev/mintcoil-parcel-message@0.1.0` |
| [Threshold Gate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-threshold-gate) | Selection | [module](controls/mintcoil-threshold-gate.js) | `@brajesh31-dev/mintcoil-threshold-gate@0.1.0` |
| [Lane Transfer](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-lane-transfer) | Selection | [module](controls/mintcoil-lane-transfer.js) | `@brajesh31-dev/mintcoil-lane-transfer@0.1.0` |
| [Seal Dialog](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-seal-dialog) | Actions | [module](controls/mintcoil-seal-dialog.js) | `@brajesh31-dev/mintcoil-seal-dialog@0.1.0` |
| [Service Lift](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-service-lift) | Navigation | [module](controls/mintcoil-service-lift.js) | `@brajesh31-dev/mintcoil-service-lift@0.1.0` |
| [Viewer Split](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-viewer-split) | Selection | [module](controls/mintcoil-viewer-split.js) | `@brajesh31-dev/mintcoil-viewer-split@0.1.0` |
| [Stock Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-stock-rack) | Selection | [module](controls/mintcoil-stock-rack.js) | `@brajesh31-dev/mintcoil-stock-rack@0.1.0` |
| [Note Roll](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-note-roll) | Input | [module](controls/mintcoil-note-roll.js) | `@brajesh31-dev/mintcoil-note-roll@0.1.0` |
| [Manifest Scanner](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-manifest-scanner) | Input | [module](controls/mintcoil-manifest-scanner.js) | `@brajesh31-dev/mintcoil-manifest-scanner@0.1.0` |
| [Text Budget](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-text-budget) | Input | [module](controls/mintcoil-text-budget.js) | `@brajesh31-dev/mintcoil-text-budget@0.1.0` |
| [Copy Stamp](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-copy-stamp) | Actions | [module](controls/mintcoil-copy-stamp.js) | `@brajesh31-dev/mintcoil-copy-stamp@0.1.0` |
| [Ratio Counter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-ratio-counter) | Input | [module](controls/mintcoil-ratio-counter.js) | `@brajesh31-dev/mintcoil-ratio-counter@0.1.0` |
| [Date Span](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-date-span) | Input | [module](controls/mintcoil-date-span.js) | `@brajesh31-dev/mintcoil-date-span@0.1.0` |
| [Pair Tray](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-pair-tray) | Selection | [module](controls/mintcoil-pair-tray.js) | `@brajesh31-dev/mintcoil-pair-tray@0.1.0` |
| [Replace Punch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-replace-punch) | Input | [module](controls/mintcoil-replace-punch.js) | `@brajesh31-dev/mintcoil-replace-punch@0.1.0` |
| [Mean Gauge](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-mean-gauge) | Input | [module](controls/mintcoil-mean-gauge.js) | `@brajesh31-dev/mintcoil-mean-gauge@0.1.0` |
| [Round Robin](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-round-robin) | Actions | [module](controls/mintcoil-round-robin.js) | `@brajesh31-dev/mintcoil-round-robin@0.1.0` |
| [Case Shutter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-case-shutter) | Input | [module](controls/mintcoil-case-shutter.js) | `@brajesh31-dev/mintcoil-case-shutter@0.1.0` |
| [Match Dock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-match-dock) | Input | [module](controls/mintcoil-match-dock.js) | `@brajesh31-dev/mintcoil-match-dock@0.1.0` |
| [Expiry Capsule](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-expiry-capsule) | Actions | [module](controls/mintcoil-expiry-capsule.js) | `@brajesh31-dev/mintcoil-expiry-capsule@0.1.0` |
| [Blend Chamber](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-blend-chamber) | Input | [module](controls/mintcoil-blend-chamber.js) | `@brajesh31-dev/mintcoil-blend-chamber@0.1.0` |
| [Format Register](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-format-register) | Input | [module](controls/mintcoil-format-register.js) | `@brajesh31-dev/mintcoil-format-register@0.1.0` |
| [Chord Panel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-chord-panel) | Input | [module](controls/mintcoil-chord-panel.js) | `@brajesh31-dev/mintcoil-chord-panel@0.1.0` |
| [Quorum Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-quorum-rack) | Selection | [module](controls/mintcoil-quorum-rack.js) | `@brajesh31-dev/mintcoil-quorum-rack@0.1.0` |
| [Bucket Valve](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-bucket-valve) | Input | [module](controls/mintcoil-bucket-valve.js) | `@brajesh31-dev/mintcoil-bucket-valve@0.1.0` |
| [Diff Clip](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-diff-clip) | Input | [module](controls/mintcoil-diff-clip.js) | `@brajesh31-dev/mintcoil-diff-clip@0.1.0` |
| [Coin Counter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-coin-counter) | Input | [module](controls/mintcoil-coin-counter.js) | `@brajesh31-dev/mintcoil-coin-counter@0.1.0` |
| [Offset Clock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-offset-clock) | Input | [module](controls/mintcoil-offset-clock.js) | `@brajesh31-dev/mintcoil-offset-clock@0.1.0` |
| [Column Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-column-rack) | Selection | [module](controls/mintcoil-column-rack.js) | `@brajesh31-dev/mintcoil-column-rack@0.1.0` |
| [Set Hopper](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-set-hopper) | Input | [module](controls/mintcoil-set-hopper.js) | `@brajesh31-dev/mintcoil-set-hopper@0.1.0` |
| [Weighted Beam](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-weighted-beam) | Input | [module](controls/mintcoil-weighted-beam.js) | `@brajesh31-dev/mintcoil-weighted-beam@0.1.0` |
| [Duration Gears](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-duration-gears) | Input | [module](controls/mintcoil-duration-gears.js) | `@brajesh31-dev/mintcoil-duration-gears@0.1.0` |
| [Easing Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-easing-rail) | Actions | [module](controls/mintcoil-easing-rail.js) | `@brajesh31-dev/mintcoil-easing-rail@0.1.0` |
| [Exposure Projector](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-exposure-projector) | Input | [module](controls/mintcoil-exposure-projector.js) | `@brajesh31-dev/mintcoil-exposure-projector@0.1.0` |
| [Snap Board](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-snap-board) | Input | [module](controls/mintcoil-snap-board.js) | `@brajesh31-dev/mintcoil-snap-board@0.1.0` |
| [Mixture Meter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-mixture-meter) | Input | [module](controls/mintcoil-mixture-meter.js) | `@brajesh31-dev/mintcoil-mixture-meter@0.1.0` |
| [Workday Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-workday-rack) | Input | [module](controls/mintcoil-workday-rack.js) | `@brajesh31-dev/mintcoil-workday-rack@0.1.0` |
| [Crop Viewer](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-crop-viewer) | Actions | [module](controls/mintcoil-crop-viewer.js) | `@brajesh31-dev/mintcoil-crop-viewer@0.1.0` |
| [Corner Forge](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-corner-forge) | Input | [module](controls/mintcoil-corner-forge.js) | `@brajesh31-dev/mintcoil-corner-forge@0.1.0` |
| [Type Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-type-press) | Input | [module](controls/mintcoil-type-press.js) | `@brajesh31-dev/mintcoil-type-press@0.1.0` |
| [Gradient Lens](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-gradient-lens) | Input | [module](controls/mintcoil-gradient-lens.js) | `@brajesh31-dev/mintcoil-gradient-lens@0.1.0` |
| [Shadow Stage](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-shadow-stage) | Input | [module](controls/mintcoil-shadow-stage.js) | `@brajesh31-dev/mintcoil-shadow-stage@0.1.0` |
| [Align Platform](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-align-platform) | Input | [module](controls/mintcoil-align-platform.js) | `@brajesh31-dev/mintcoil-align-platform@0.1.0` |
| [Direction Printer](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-direction-printer) | Input | [module](controls/mintcoil-direction-printer.js) | `@brajesh31-dev/mintcoil-direction-printer@0.1.0` |
| [Pixel Loupe](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-pixel-loupe) | Input | [module](controls/mintcoil-pixel-loupe.js) | `@brajesh31-dev/mintcoil-pixel-loupe@0.1.0` |
| [Path Measure](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-path-measure) | Input | [module](controls/mintcoil-path-measure.js) | `@brajesh31-dev/mintcoil-path-measure@0.1.0` |
| [JSON Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-json-press) | Input | [module](controls/mintcoil-json-press.js) | `@brajesh31-dev/mintcoil-json-press@0.1.0` |
| [URL Ticket](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-url-ticket) | Input | [module](controls/mintcoil-url-ticket.js) | `@brajesh31-dev/mintcoil-url-ticket@0.1.0` |
| [Markdown Plate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-markdown-plate) | Input | [module](controls/mintcoil-markdown-plate.js) | `@brajesh31-dev/mintcoil-markdown-plate@0.1.0` |
| [Branch Check](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-branch-check) | Input | [module](controls/mintcoil-branch-check.js) | `@brajesh31-dev/mintcoil-branch-check@0.1.0` |
| [Silhouette Valve](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-silhouette-valve) | Input | [module](controls/mintcoil-silhouette-valve.js) | `@brajesh31-dev/mintcoil-silhouette-valve@0.1.0` |
| [Frame Reel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-frame-reel) | Input | [module](controls/mintcoil-frame-reel.js) | `@brajesh31-dev/mintcoil-frame-reel@0.1.0` |
| [CSV Docket](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-csv-docket) | Input | [module](controls/mintcoil-csv-docket.js) | `@brajesh31-dev/mintcoil-csv-docket@0.1.0` |
| [Decimal Lathe](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-decimal-lathe) | Input | [module](controls/mintcoil-decimal-lathe.js) | `@brajesh31-dev/mintcoil-decimal-lathe@0.1.0` |
| [Record Sieve](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-record-sieve) | Input | [module](controls/mintcoil-record-sieve.js) | `@brajesh31-dev/mintcoil-record-sieve@0.1.0` |
| [Date Shift](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-date-shift) | Input | [module](controls/mintcoil-date-shift.js) | `@brajesh31-dev/mintcoil-date-shift@0.1.0` |
| [Text Slice](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-text-slice) | Input | [module](controls/mintcoil-text-slice.js) | `@brajesh31-dev/mintcoil-text-slice@0.1.0` |
| [Change Balance](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-change-balance) | Input | [module](controls/mintcoil-change-balance.js) | `@brajesh31-dev/mintcoil-change-balance@0.1.0` |
| [Score Cutoff](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-score-cutoff) | Input | [module](controls/mintcoil-score-cutoff.js) | `@brajesh31-dev/mintcoil-score-cutoff@0.1.0` |
| [Find Index](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-find-index) | Input | [module](controls/mintcoil-find-index.js) | `@brajesh31-dev/mintcoil-find-index@0.1.0` |
| [Key Assignment](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-key-assignment) | Input | [module](controls/mintcoil-key-assignment.js) | `@brajesh31-dev/mintcoil-key-assignment@0.1.0` |
| [Queue Gate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-queue-gate) | Input | [module](controls/mintcoil-queue-gate.js) | `@brajesh31-dev/mintcoil-queue-gate@0.1.0` |
| [Label Proof](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-label-proof) | Input | [module](controls/mintcoil-label-proof.js) | `@brajesh31-dev/mintcoil-label-proof@0.1.0` |
| [Grid Span](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-grid-span) | Input | [module](controls/mintcoil-grid-span.js) | `@brajesh31-dev/mintcoil-grid-span@0.1.0` |
| [Border Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-border-press) | Input | [module](controls/mintcoil-border-press.js) | `@brajesh31-dev/mintcoil-border-press@0.1.0` |
| [Optical Fit](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-optical-fit) | Input | [module](controls/mintcoil-optical-fit.js) | `@brajesh31-dev/mintcoil-optical-fit@0.1.0` |
| [Logarithmic Dial](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-logarithmic-dial) | Input | [module](controls/mintcoil-logarithmic-dial.js) | `@brajesh31-dev/mintcoil-logarithmic-dial@0.1.0` |
| [Preset Slots](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-preset-slots) | Input | [module](controls/mintcoil-preset-slots.js) | `@brajesh31-dev/mintcoil-preset-slots@0.1.0` |
| [Document Carousel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-document-carousel) | Input | [module](controls/mintcoil-document-carousel.js) | `@brajesh31-dev/mintcoil-document-carousel@0.1.0` |
| [Debounce Clock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-debounce-clock) | Input | [module](controls/mintcoil-debounce-clock.js) | `@brajesh31-dev/mintcoil-debounce-clock@0.1.0` |
| [Tally Difference](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tally-difference) | Input | [module](controls/mintcoil-tally-difference.js) | `@brajesh31-dev/mintcoil-tally-difference@0.1.0` |
| [Route Breadcrumb](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-route-breadcrumb) | Navigation | [module](controls/mintcoil-route-breadcrumb.js) | `@brajesh31-dev/mintcoil-route-breadcrumb@0.1.0` |
| [Command Shelf](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-command-shelf) | Navigation | [module](controls/mintcoil-command-shelf.js) | `@brajesh31-dev/mintcoil-command-shelf@0.1.0` |
| [Notification Channels](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-notification-channels) | Input | [module](controls/mintcoil-notification-channels.js) | `@brajesh31-dev/mintcoil-notification-channels@0.1.0` |
| [Scroll Shuttle](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-scroll-shuttle) | Navigation | [module](controls/mintcoil-scroll-shuttle.js) | `@brajesh31-dev/mintcoil-scroll-shuttle@0.1.0` |
| [Popover Dock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-popover-dock) | Input | [module](controls/mintcoil-popover-dock.js) | `@brajesh31-dev/mintcoil-popover-dock@0.1.0` |
| [Inline Edit Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-inline-edit-press) | Input | [module](controls/mintcoil-inline-edit-press.js) | `@brajesh31-dev/mintcoil-inline-edit-press@0.1.0` |
| [View Dock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-view-dock) | Navigation | [module](controls/mintcoil-view-dock.js) | `@brajesh31-dev/mintcoil-view-dock@0.1.0` |
| [Tracking Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tracking-rail) | Input | [module](controls/mintcoil-tracking-rail.js) | `@brajesh31-dev/mintcoil-tracking-rail@0.1.0` |
| [Aspect Coupler](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-aspect-coupler) | Input | [module](controls/mintcoil-aspect-coupler.js) | `@brajesh31-dev/mintcoil-aspect-coupler@0.1.0` |
| [Time Window](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-time-window) | Input | [module](controls/mintcoil-time-window.js) | `@brajesh31-dev/mintcoil-time-window@0.1.0` |
| [Density Fan](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-density-fan) | Navigation | [module](controls/mintcoil-density-fan.js) | `@brajesh31-dev/mintcoil-density-fan@0.1.0` |
| [Pivot Turntable](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-pivot-turntable) | Input | [module](controls/mintcoil-pivot-turntable.js) | `@brajesh31-dev/mintcoil-pivot-turntable@0.1.0` |
| [Accordion Bay](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-accordion-bay) | Navigation | [module](controls/mintcoil-accordion-bay.js) | `@brajesh31-dev/mintcoil-accordion-bay@0.1.0` |
| [Closable Tab Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-closable-tab-rail) | Navigation | [module](controls/mintcoil-closable-tab-rail.js) | `@brajesh31-dev/mintcoil-closable-tab-rail@0.1.0` |
| [Validation Station](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-validation-station) | Input | [module](controls/mintcoil-validation-station.js) | `@brajesh31-dev/mintcoil-validation-station@0.1.0` |
| [Sticky Header](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-sticky-header) | Navigation | [module](controls/mintcoil-sticky-header.js) | `@brajesh31-dev/mintcoil-sticky-header@0.1.0` |
| [Flex Axis](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-flex-axis) | Input | [module](controls/mintcoil-flex-axis.js) | `@brajesh31-dev/mintcoil-flex-axis@0.1.0` |
| [Serial Mask](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-serial-mask) | Input | [module](controls/mintcoil-serial-mask.js) | `@brajesh31-dev/mintcoil-serial-mask@0.1.0` |
| [Image Position](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-image-position) | Input | [module](controls/mintcoil-image-position.js) | `@brajesh31-dev/mintcoil-image-position@0.1.0` |
| [Date Format](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-date-format) | Input | [module](controls/mintcoil-date-format.js) | `@brajesh31-dev/mintcoil-date-format@0.1.0` |
| [Opacity Blend](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-opacity-blend) | Input | [module](controls/mintcoil-opacity-blend.js) | `@brajesh31-dev/mintcoil-opacity-blend@0.1.0` |
| [Snap Track](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-snap-track) | Navigation | [module](controls/mintcoil-snap-track.js) | `@brajesh31-dev/mintcoil-snap-track@0.1.0` |
| [Reading Measure](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-reading-measure) | Input | [module](controls/mintcoil-reading-measure.js) | `@brajesh31-dev/mintcoil-reading-measure@0.1.0` |
| [Text Align Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-text-align-press) | Input | [module](controls/mintcoil-text-align-press.js) | `@brajesh31-dev/mintcoil-text-align-press@0.1.0` |
| [Autocomplete Chute](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-autocomplete-chute) | Input | [module](controls/mintcoil-autocomplete-chute.js) | `@brajesh31-dev/mintcoil-autocomplete-chute@0.1.0` |
| [Tree Branches](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tree-branches) | Navigation | [module](controls/mintcoil-tree-branches.js) | `@brajesh31-dev/mintcoil-tree-branches@0.1.0` |
| [Tag Rename](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tag-rename) | Input | [module](controls/mintcoil-tag-rename.js) | `@brajesh31-dev/mintcoil-tag-rename@0.1.0` |
| [Page Size Gate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-page-size-gate) | Navigation | [module](controls/mintcoil-page-size-gate.js) | `@brajesh31-dev/mintcoil-page-size-gate@0.1.0` |
| [Range Docket](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-range-docket) | Input | [module](controls/mintcoil-range-docket.js) | `@brajesh31-dev/mintcoil-range-docket@0.1.0` |
| [Row Detail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-row-detail) | Navigation | [module](controls/mintcoil-row-detail.js) | `@brajesh31-dev/mintcoil-row-detail@0.1.0` |
| [Gap Gauge](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-gap-gauge) | Input | [module](controls/mintcoil-gap-gauge.js) | `@brajesh31-dev/mintcoil-gap-gauge@0.1.0` |
| [Layer Order](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-layer-order) | Input | [module](controls/mintcoil-layer-order.js) | `@brajesh31-dev/mintcoil-layer-order@0.1.0` |
| [Blur Chamber](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-blur-chamber) | Input | [module](controls/mintcoil-blur-chamber.js) | `@brajesh31-dev/mintcoil-blur-chamber@0.1.0` |
| [Focus Ring](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-focus-ring) | Input | [module](controls/mintcoil-focus-ring.js) | `@brajesh31-dev/mintcoil-focus-ring@0.1.0` |
| [Underline Switch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-underline-switch) | Input | [module](controls/mintcoil-underline-switch.js) | `@brajesh31-dev/mintcoil-underline-switch@0.1.0` |
| [Wrap Selector](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-wrap-selector) | Input | [module](controls/mintcoil-wrap-selector.js) | `@brajesh31-dev/mintcoil-wrap-selector@0.1.0` |
| [Breakpoint Carriage](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-breakpoint-carriage) | Input | [module](controls/mintcoil-breakpoint-carriage.js) | `@brajesh31-dev/mintcoil-breakpoint-carriage@0.1.0` |
| [Conditional Latch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-conditional-latch) | Input | [module](controls/mintcoil-conditional-latch.js) | `@brajesh31-dev/mintcoil-conditional-latch@0.1.0` |
| [Clamp Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-clamp-rail) | Input | [module](controls/mintcoil-clamp-rail.js) | `@brajesh31-dev/mintcoil-clamp-rail@0.1.0` |
| [Recipient Tray](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-recipient-tray) | Input | [module](controls/mintcoil-recipient-tray.js) | `@brajesh31-dev/mintcoil-recipient-tray@0.1.0` |
| [Subject Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-subject-press) | Input | [module](controls/mintcoil-subject-press.js) | `@brajesh31-dev/mintcoil-subject-press@0.1.0` |
| [Snooze Bell](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-snooze-bell) | Input | [module](controls/mintcoil-snooze-bell.js) | `@brajesh31-dev/mintcoil-snooze-bell@0.1.0` |
| [File Format Gate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-file-format-gate) | Input | [module](controls/mintcoil-file-format-gate.js) | `@brajesh31-dev/mintcoil-file-format-gate@0.1.0` |
| [Line Clamp Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-line-clamp) | Input | [module](controls/mintcoil-line-clamp.js) | `@brajesh31-dev/mintcoil-line-clamp@0.1.0` |
| [Currency Wheel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-currency-wheel) | Input | [module](controls/mintcoil-currency-wheel.js) | `@brajesh31-dev/mintcoil-currency-wheel@0.1.0` |
| [Query Dock](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-query-dock) | Input | [module](controls/mintcoil-query-dock.js) | `@brajesh31-dev/mintcoil-query-dock@0.1.0` |
| [Buffer Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-buffer-rail) | Input | [module](controls/mintcoil-buffer-rail.js) | `@brajesh31-dev/mintcoil-buffer-rail@0.1.0` |
| [Normalize Press](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-normalize-press) | Input | [module](controls/mintcoil-normalize-press.js) | `@brajesh31-dev/mintcoil-normalize-press@0.1.0` |
| [Tri Filter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tri-filter) | Input | [module](controls/mintcoil-tri-filter.js) | `@brajesh31-dev/mintcoil-tri-filter@0.1.0` |
| [Tooltip Anchor](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-tooltip-anchor) | Input | [module](controls/mintcoil-tooltip-anchor.js) | `@brajesh31-dev/mintcoil-tooltip-anchor@0.1.0` |
| [Resize Jig](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-resize-jig) | Input | [module](controls/mintcoil-resize-jig.js) | `@brajesh31-dev/mintcoil-resize-jig@0.1.0` |
| [Timezone Wheel](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-timezone-wheel) | Input | [module](controls/mintcoil-timezone-wheel.js) | `@brajesh31-dev/mintcoil-timezone-wheel@0.1.0` |
| [File Digest](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-file-digest) | Input | [module](controls/mintcoil-file-digest.js) | `@brajesh31-dev/mintcoil-file-digest@0.1.0` |
| [Fraction Drums](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-fraction-drums) | Input | [module](controls/mintcoil-fraction-drums.js) | `@brajesh31-dev/mintcoil-fraction-drums@0.1.0` |
| [Byte Budget](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-byte-budget) | Input | [module](controls/mintcoil-byte-budget.js) | `@brajesh31-dev/mintcoil-byte-budget@0.1.0` |
| [Line Height Gauge](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-line-height) | Input | [module](controls/mintcoil-line-height.js) | `@brajesh31-dev/mintcoil-line-height@0.1.0` |
| [Dedup Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-dedup-rack) | Input | [module](controls/mintcoil-dedup-rack.js) | `@brajesh31-dev/mintcoil-dedup-rack@0.1.0` |
| [Collation Dial](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-collation-dial) | Input | [module](controls/mintcoil-collation-dial.js) | `@brajesh31-dev/mintcoil-collation-dial@0.1.0` |
| [Logic Gate](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-logic-gate) | Input | [module](controls/mintcoil-logic-gate.js) | `@brajesh31-dev/mintcoil-logic-gate@0.1.0` |
| [Keyboard Mode](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-keyboard-mode) | Input | [module](controls/mintcoil-keyboard-mode.js) | `@brajesh31-dev/mintcoil-keyboard-mode@0.1.0` |
| [Range Select Rack](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-range-select) | Input | [module](controls/mintcoil-range-select.js) | `@brajesh31-dev/mintcoil-range-select@0.1.0` |
| [Cursor Guide](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-cursor-guide) | Input | [module](controls/mintcoil-cursor-guide.js) | `@brajesh31-dev/mintcoil-cursor-guide@0.1.0` |
| [Table Transpose](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-table-transpose) | Input | [module](controls/mintcoil-table-transpose.js) | `@brajesh31-dev/mintcoil-table-transpose@0.1.0` |
| [Slug Stamp](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-slug-stamp) | Input | [module](controls/mintcoil-slug-stamp.js) | `@brajesh31-dev/mintcoil-slug-stamp@0.1.0` |
| [Repeat Step](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-repeat-step) | Input | [module](controls/mintcoil-repeat-step.js) | `@brajesh31-dev/mintcoil-repeat-step@0.1.0` |
| [Grapheme Meter](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-grapheme-meter) | Input | [module](controls/mintcoil-grapheme-meter.js) | `@brajesh31-dev/mintcoil-grapheme-meter@0.1.0` |
| [Color Format Dial](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-color-format) | Input | [module](controls/mintcoil-color-format.js) | `@brajesh31-dev/mintcoil-color-format@0.1.0` |
| [Draft Baseline](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-draft-baseline) | Input | [module](controls/mintcoil-draft-baseline.js) | `@brajesh31-dev/mintcoil-draft-baseline@0.1.0` |
| [Delimiter Switch](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-delimiter-switch) | Input | [module](controls/mintcoil-delimiter-switch.js) | `@brajesh31-dev/mintcoil-delimiter-switch@0.1.0` |
| [Field State](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-field-state) | Input | [module](controls/mintcoil-field-state.js) | `@brajesh31-dev/mintcoil-field-state@0.1.0` |
| [Timecode Gear](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-timecode-gear) | Input | [module](controls/mintcoil-timecode-gear.js) | `@brajesh31-dev/mintcoil-timecode-gear@0.1.0` |
| [Focus Rail](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-focus-rail) | Input | [module](controls/mintcoil-focus-rail.js) | `@brajesh31-dev/mintcoil-focus-rail@0.1.0` |
| [Relative Time Stamp](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-relative-time) | Input | [module](controls/mintcoil-relative-time.js) | `@brajesh31-dev/mintcoil-relative-time@0.1.0` |
| [Image Probe](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-image-probe) | Input | [module](controls/mintcoil-image-probe.js) | `@brajesh31-dev/mintcoil-image-probe@0.1.0` |
| [Phrase Seal](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-phrase-seal) | Input | [module](controls/mintcoil-phrase-seal.js) | `@brajesh31-dev/mintcoil-phrase-seal@0.1.0` |
| [Final Proof](https://brajesh31-dev.github.io/mintcoil-arcade-controls/demo.html?control=mintcoil-final-proof) | Input | [module](controls/mintcoil-final-proof.js) | `@brajesh31-dev/mintcoil-final-proof@0.1.0` |

## Verification and distribution

Source checks, browser interaction, offline installation, live Pages and actual registry availability are different gates. Historical successful CI and Pages are evidence for that revision only. The planned release consists of exact original code and its embedded original art, applicable license and notice, documentation and a minimal package manifest. Loose WebP assets, the gallery HTML, test scripts and unrelated source files are excluded from distribution candidates. See [test strategy](docs/TESTING.md), [release verification](docs/RELEASE.md) and [distribution](docs/DISTRIBUTION.md). The root manifest remains private; npm submissions are not part of this work.

## Contributing and rights

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [NOTICE.md](NOTICE.md), [LICENSE](LICENSE), [CHANGELOG.md](CHANGELOG.md) and [support](SUPPORT.md). Original author-owned work is documented by the repository notice. Never assume permission to redistribute unrelated artwork, recordings or third-party media.


## Verified offline distribution evidence

[Archive inventories and test evidence](docs/STAGING-INVENTORY.md) record 609 independently verified package candidates: 203 GitHub-ready, 203 public npm organization-ready and 203 personal-ready. No registry publication is claimed; actual public npm submissions remain paused. [Artwork rights and provenance](docs/RIGHTS.md).
