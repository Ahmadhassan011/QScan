# Validation set and ground truth

Status: needs-triage

## Context

The brief requires validating on at least 50 of our own images with different correction needs. The graders' test set covers printed/handwritten pages, forms, diagrams, clutter, rotation, perspective distortion, shadows, noise, blur and invalid inputs.

## To decide

- How to collect and label the 50+ **Captures**.
- Which metrics to compute (page localization, corner error, skew error, readability).

## Notes from grilling

Recommended: annotate the four corners of each **Page** (JSON/CSV), tag each **Capture** with its conditions, and build an evaluation script early so every pipeline change produces numbers for the report. Depends on 02 for the comparison it feeds.
