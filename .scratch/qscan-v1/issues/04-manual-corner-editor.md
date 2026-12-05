# 04: Manual corner editor

**What to build:** Selecting a Page opens an editor where the user drags the four corner handles on a downscaled preview of the Capture. A magnifier appears while dragging, a "Reset to detected" button restores the detected corners, and a live preview shows the corrected Scan as the corners move. Setting corners by hand clears the Page's Needs Review state.

**Blocked by:** 03 (Detection Failure and Needs Review)

**Status:** ready-for-agent

- [ ] The four corner handles can be dragged, and the corners are stored in the Capture's full-resolution pixel coordinates
- [ ] A magnifier around the cursor appears while a handle is being dragged
- [ ] The live preview of the corrected Scan updates as the corners change, without rendering at full resolution
- [ ] "Reset to detected" restores the detected corners
- [ ] Setting corners clears Needs Review, and the Page list and failure panel update to match
- [ ] Export uses the edited corners
- [ ] Session tests cover setting corners, resetting them, and clearing Needs Review
