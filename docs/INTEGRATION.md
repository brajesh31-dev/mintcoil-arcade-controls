# Integration recipes

## Controlled values

A simple host can assign a verified control property and read native FormData rather than parsing a label. Use one registration per tag and load the module before creating or updating the element.

```html
<form id="rating">
  <mintcoil-prize-dial-rating name="stars"></mintcoil-prize-dial-rating>
  <button type="reset">Reset</button>
</form>
<output id="stars"></output>
<script type="module">
import './mintcoil-prize-dial-rating.js';
const form = document.querySelector('#rating');
const rating = form.querySelector('mintcoil-prize-dial-rating');
const show = () => {
  document.querySelector('#stars').textContent =
    String(new FormData(form).get('stars'));
};
rating.value = 3;
rating.addEventListener('change', show);
form.addEventListener('reset', () => setTimeout(show, 0));
show();
</script>
```

This is a local integration illustration; no package is installed and no form submission is required.

## Caller-owned records

Ticket Search uses a string array of local records and exposes matches. Gear Sort instead consumes name/stock objects and exposes sorted data. They are different contracts. Do not pass private customer records into the public gallery; use neutral sample labels.

## Lifecycle and forms

Use a unique name for each independent value. Disable a control using the supported native form lifecycle rather than hiding its focus target. Reset restores each component's source-defined default, not an arbitrary application snapshot. Read after the reset task. A host form controls external submission, so prevent submission when showing a local playground.

Use feature detection for optional browser features and preserve semantic error messages. For application-provided callbacks, pass synthetic work, honor abort signals, and never infer that cancelled UI state guarantees external cancellation.

See [API reference](API.md), [privacy](PRIVACY.md) and [troubleshooting](TROUBLESHOOTING.md).
