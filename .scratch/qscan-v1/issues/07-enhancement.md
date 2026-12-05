# 07: Enhancement

**What to build:** Every Scan is enhanced before it is converted to its Scan Mode: shadows and uneven lighting are removed, noise is reduced, and contrast and sharpness are improved, all without losing faint handwriting or thin lines. Each step uses one straightforward method; comparing alternatives is deferred to `.scratch/later-versions/issues/02-pipeline-strategy.md`. Each step is an internal function with clear inputs and outputs, so that it can be swapped later.

**Blocked by:** 06 (Scan Modes)

**Status:** ready-for-agent

- [ ] On a synthetic Page with a shading gradient, the background variance after enhancement is clearly lower than before
- [ ] On a synthetic Page with added noise, the background noise is reduced while thin text strokes remain present
- [ ] Contrast between text and background increases
- [ ] Enhancement applies in all three Scan Modes, and previews and exports match
- [ ] The methods chosen are named in `DISCLOSURE.md` wherever third-party code or models are used
