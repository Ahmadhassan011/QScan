# 10: Background processing

**What to build:** Detection and export run on a worker thread so the window stays responsive. A progress bar shows the progress, and a cancel button stops the work cleanly. The processing package reports progress through a callback and checks a cancellation flag, and stays free of Qt.

**Blocked by:** 02 (Folders, formats and Invalid Inputs)

**Status:** ready-for-agent

- [ ] The window stays responsive while a batch of Captures is detected and while a Document is exported
- [ ] The progress bar advances once per Capture during detection and once per Scan during export
- [ ] Cancel stops detection or export cleanly, with no crash and no half-written PDF
- [ ] Session tests cover the progress callback and cancellation
