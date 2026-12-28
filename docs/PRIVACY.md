# Privacy and local data boundaries

This catalogue is a local UI demonstration, not an account, banking, booking, messaging or records system. It provides no required backend or third-party artwork fetch. Hosting a form or loading an application callback may introduce new behavior outside the component.

| Feature | Actual boundary | Demonstration rule |
|---|---|---|
| Intake Capsule | Selects local file metadata; bounded list, no upload | Synthetic filenames, no confidential documents |
| Manifest Scanner | Reads chosen bounded local JSON, validates shape | Synthetic local sample only |
| File Digest / Image Probe | Reads a selected bounded file locally | No confidential, identity or medical files |
| Copy Stamp | Deliberate clipboard write, permission-dependent | Do not use real credentials or clipboard contents |
| Receipt/Photo/Crop Export | Explicit local Blob/image download | No actual export in governance audit |
| Safe Password | Practice raw text value exposed via form; UI masking only | Never enter a real password |
| Drawer Save | Browser localStorage under configurable key | Use synthetic text and distinct keys; reset is not deletion |
| Refresh Crank | Injected callback can have caller-defined side effects | Local deterministic mock; honor abort |
| Address Label | Native email validation, no sending | Neutral fictional placeholder |
| Recipient Tray / Subject Press | Local draft fields, no communication | Do not enter real recipient details |
| Host forms | Caller decides submission behavior | Prevent submission in demos |

The built-in demo masks its exported display for designated secret controls, not the underlying value. Same-origin scripts may see localStorage. Browser permission and a deliberate gesture may be needed for clipboard or file interfaces. Explicitly tell users before adding external handling of any value.

Do not share secrets in issue bodies, screenshots, debug logs or archive manifests. Use [private vulnerability reporting](../SECURITY.md) for security-sensitive information.
