# Accessibility

A physical metaphor is supplementary to, not a substitute for, the actionable semantic control. Keep native button, range, text, checkbox and radio semantics where implemented. Use visible focus and accessible labels. Never require a mouse-only movement to reach a value.

## Test by interaction

| Pattern | Existing control | What to inspect |
|---|---|---|
| Selection | Prize Dial Rating | Native radio group, clear/reset and announced state |
| Tabs | Carousel Tabs | Selection and real matching panel |
| Drag | Band Range | Native ranges offer an alternate path; endpoints cannot cross |
| Toolbar | Focus Rail | Focus differs from selection; arrow/Home/End and activation |
| Modal | Seal Dialog | Confirmation, cancellation and focus return |
| Invalid text | Field State | Native required/readonly/disabled behavior and form exclusion |
| Visual sample | Spotlight Contrast | Numeric output and text; do not rely on color alone |

## Responsive and motion checks

The existing browser matrix specifies 930, 390 and 320 CSS pixels with both standard and reduced motion. Inspect keyboard-only operation, visible focus, label wrapping, horizontal overflow, disabled behavior, independent instances and reset. Verify actual form state after any visual transition. A reduced-motion preference should skip nonessential choreography, without moving the final value or invalidating an event contract.

No sound autoplays. Optional nonmusical contact effects should remain off in verification and must never be needed to discover the input's state. A visual status should have text, not sound alone.

The public gallery demonstrates interaction; it is not a blanket WCAG conformance certification. Report a concrete browser/viewport/input sequence in [support](../SUPPORT.md), and distinguish expected from observed behavior.
