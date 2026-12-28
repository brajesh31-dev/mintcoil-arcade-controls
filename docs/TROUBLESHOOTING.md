# Troubleshooting

## Unknown custom element

Check the loaded source path, registered tag and module type. The catalogue uses the exact slug; a title is not a tag. Use `type="module"` from a static server and load a tag once. A second separately copied registration may throw.

## Unexpected form value

Read the [actual API](API.md), use the component's name, inspect native FormData and compare before/after reset in the next task. A multi-value control can serialize JSON or CSV rather than a simple number. Disabled and invalid states may alter validity or inclusion; inspect both.

## Visible state lags

Some controls deliberately stage a delivery, latch or visual transition. Check whether the committed state differs from the pending state. Cancel or reset through the documented path and test reduced motion. A changing illustration alone does not prove the model committed.

## Browser permission denied

Do not bypass clipboard permission. Use a neutral mock or user-approved explicit gesture. File and image controls need an appropriate selected file and valid schema/format. Keep file size within the component's documented bounded input. Export controls generate a local file only after deliberate action; don't automatically invoke them.

## Local storage

Drawer Save's default key is shared for the origin. Assign a distinct storage key if independent values are desired. Reset restores the draft default, not a guarantee of storage deletion. Storage may be unavailable in a restricted context.

## Install failure

A candidate name does not imply a public release. Use the exact reviewed local module or authorized offline archive. Check package version, registry namespace, and integrity against the actual release rather than retrying with unrelated packages. See [installation](INSTALL.md) and [distribution](DISTRIBUTION.md).
