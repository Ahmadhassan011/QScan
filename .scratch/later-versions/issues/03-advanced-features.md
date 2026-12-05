# Advanced features

Status: needs-triage

## Context

The brief suggests (not limits to): curved-page dewarping, glare removal, two-page separation, blur detection, duplicate/blank-page removal. Novel features must be functional and supported by accurate output; originality and demonstrated improvement are graded.

## To decide

- Which features to build, and in what order.

## Notes from grilling

Recommended: a few done well rather than many done shallowly. Candidates: glare removal, blur detection with a warning, blank/duplicate **Page** removal. Two-page separation is already allowed for by the glossary (a **Capture** may hold two **Pages**). Curved-page dewarping is the hardest. Video input (01) could reuse blur detection.

Also a candidate: automatic 90°/180° orientation detection (text-direction analysis). v1 fixes only small residual skew automatically and offers manual 90° rotate buttons.
