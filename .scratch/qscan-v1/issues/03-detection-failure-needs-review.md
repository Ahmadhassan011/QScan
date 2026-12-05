# 03: Detection Failure and Needs Review

**What to build:** When the detector finds no Page in a readable Capture, the app uses the whole image's corners as the Page and marks it Needs Review with the reason "Detection Failure", and the batch continues. Needs Review Pages are highlighted in the Page list and appear in the failure panel and in `report.txt`.

**Blocked by:** 02 (Folders, formats and Invalid Inputs)

**Status:** ready-for-agent

- [ ] A Capture with no detectable Page (for example, a blank or featureless image) gives a Page with the whole image's corners, Needs Review set, and the reason "Detection Failure"
- [ ] A Detection Failure never raises an error or stops the batch
- [ ] Needs Review Pages are visibly highlighted in the Page list
- [ ] The failure panel and `report.txt` list each Detection Failure
- [ ] A session test covers the fallback corners and the Needs Review state
