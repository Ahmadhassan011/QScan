# 08: Skew and 90° rotation

**What to build:** After the perspective is corrected, small leftover skew is fixed automatically so that text lines come out horizontal. The editor gains rotate-left and rotate-right buttons that turn a Scan by 90°, and the preview and export follow.

**Blocked by:** 04 (Manual corner editor)

**Status:** ready-for-agent

- [ ] A synthetic Page with a small residual rotation produces a Scan whose skew is below a small threshold
- [ ] Rotate-left and rotate-right turn the Scan by 90°, swapping its width and height in the preview and the export
- [ ] Rotation is kept per Page and survives corner edits
- [ ] Session tests cover deskew and rotation
