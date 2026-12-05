# Pipeline strategy and baseline comparison

Status: needs-triage

## Context

The brief requires locating **Page** boundaries in cluttered backgrounds, and requires designing and justifying our own pipeline, comparing alternatives against a baseline, and performing failure analysis. Grading assesses automatic results before manual correction (page localization, corner/skew error).

## To decide

- The baseline detector.
- The alternative detector(s) to compare against it (classical, e.g. Hough lines / GrabCut, or a disclosed pretrained segmentation model).
- Alternative enhancement methods (shadow/illumination removal, denoising, contrast, sharpening) to compare against v1's straightforward methods.
- Whether pipeline stages are pluggable so alternatives can be compared side by side.

## Notes from grilling

Recommended: classical baseline (Canny edges + contours + 4-point polygon approximation), a more clutter-robust primary detector picked by experiment, and pluggable stages.
