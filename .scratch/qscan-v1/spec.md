# QScan v1: desktop document scanner

Status: ready-for-agent

## Problem Statement

I photograph physical documents with a phone: printed and handwritten pages, forms and diagrams. The photos are taken at an angle, on cluttered desks, under uneven lighting, sometimes rotated, noisy or blurred. These raw photos are hard to read, look unprofessional, and can't be combined into one tidy document. I need a desktop tool that turns a folder of such photos into clean, readable, geometrically corrected Scans and an ordered multi-page PDF. It must find each Page automatically, let me fix it when it gets one wrong, never touch my original files, and tell me clearly when something failed.

## Solution

QScan v1 is a desktop app built with PySide6. I open image files or folders. The app loads each Capture, skipping and reporting any Invalid Input. It then detects the Page in each Capture automatically. If it finds none, it uses the whole image as the Page and marks it Needs Review. In a review screen I see every Page with a downscaled preview. I can drag its four corners with a magnifier, reset them to the detected ones, rotate by 90°, choose a Scan Mode (Colour, Grayscale or Black-and-White) per Scan or as the Document default, and reorder the Pages by dragging. When I export, the app renders every Scan at full resolution in a background thread, with a progress bar and cancel. It corrects perspective and small skew, and removes shadows and uneven lighting, reduces noise, and improves contrast and sharpness. It writes the Scans and one PDF of the Document to an output folder I choose, together with a `report.txt` listing every failure and Needs Review Page.

## User Stories

### Loading Captures

1. As a user, I want to open one or more image files, so that I can scan specific photos.
2. As a user, I want to open a whole folder, so that I can scan a batch of photos at once.
3. As a user, I want JPG, PNG, BMP, TIFF and WEBP files accepted, so that photos from common sources work.
4. As a user, I want the rotation a phone stores in a photo's EXIF data applied on load, so that phone photos appear upright before processing.
5. As a user, I want unreadable or unsupported files reported as Invalid Input with a reason, so that I know which files were skipped and why.
6. As a user, I want a batch to keep going when one file is an Invalid Input, so that one bad file doesn't stop the rest.
7. As a user, I want non-image files in a folder handled without crashing, so that I can point the app at a messy folder.
8. As a user, I want my original files never modified, moved or deleted, so that my source photos are always safe.

### Page detection

9. As a user, I want the Page in each Capture located automatically, so that most Captures need no manual work.
10. As a user, I want detection to work on cluttered backgrounds, so that I don't need a clean surface to photograph on.
11. As a user, I want a Capture with no detectable Page to fall back to the whole image as its Page, so that I can still rescue it by hand.
12. As a user, I want such a Page marked Needs Review with the reason "Detection Failure", so that I know it needs my attention.
13. As a user, I want detection to run in the background with a progress bar, so that the window stays responsive on large batches.
14. As a user, I want to cancel a running batch, so that I'm not stuck waiting if I chose the wrong folder.

### Review and manual correction

15. As a user, I want to see every Page in a list with a thumbnail, so that I can review the whole Document at a glance.
16. As a user, I want Needs Review Pages to stand out visually, so that I can find the ones that need attention.
17. As a user, I want to drag four corner handles on a Page's preview, so that I can fix a wrong detection.
18. As a user, I want a magnifier while dragging a corner, so that I can place it precisely on a downscaled preview.
19. As a user, I want a live preview of the corrected Scan while I adjust corners, so that I can see the result straight away.
20. As a user, I want a "Reset to detected" button, so that I can undo my corner changes.
21. As a user, I want my manual corner adjustment to clear the Page's Needs Review state, so that the list shows I've handled it.
22. As a user, I want buttons to rotate a Scan by 90° either way, so that I can fix Pages that come out sideways or upside down.
23. As a user, I want small leftover skew corrected automatically, so that text lines come out horizontal without manual work.
24. As a user, I want corner edits and Scan Mode changes to feel instant, so that reviewing many Pages is quick.

### Scan Modes and enhancement

25. As a user, I want to set a default Scan Mode for the Document, so that I can choose the style of all Scans at once.
26. As a user, I want to override the Scan Mode for one Scan, so that a colour diagram can stay Colour in a Document that is otherwise Black-and-White.
27. As a user, I want a Colour mode that keeps the document's colours but evens out the lighting, so that coloured content stays faithful.
28. As a user, I want a Grayscale mode, so that I get compact, neutral Scans.
29. As a user, I want a high-contrast Black-and-White mode, so that text Scans look like crisp photocopies.
30. As a user, I want shadows and uneven lighting removed, so that the paper looks evenly lit.
31. As a user, I want noise reduced without blurring the text, so that Scans look clean but stay readable.
32. As a user, I want contrast and sharpness improved without losing faint handwriting or thin lines, so that all the content is preserved.

### Ordering

33. As a user, I want Pages ordered by natural filename order by default, so that `img2` comes before `img10`.
34. As a user, I want to reorder Pages by dragging them in the list, so that I can fix the Document's order before export.

### Export

35. As a user, I want to choose an output folder, so that I control where results go.
36. As a user, I want export refused if the output folder is the same as a Capture's folder, so that originals can't be mixed up with or overwritten by outputs.
37. As a user, I want existing files in the output folder never overwritten, with a suffix added to new names instead, so that earlier exports are safe.
38. As a user, I want each Scan saved as its own image, so that I can use single Pages separately.
39. As a user, I want Black-and-White and Grayscale Scans saved as PNG, so that text stays sharp and files stay small.
40. As a user, I want Colour Scans saved as high-quality JPEG, so that colour Scans stay a reasonable size.
41. As a user, I want one PDF of the whole Document, in the order I set, so that I have a single shareable file.
42. As a user, I want each PDF page to keep its Scan's natural size at 300 DPI, so that the Page's proportions are never distorted.
43. As a user, I want the PDF to embed the Scans without re-encoding them, so that the PDF matches the Scans exactly.
44. As a user, I want full-resolution rendering to run in the background with a progress bar and cancel, so that exporting a large Document doesn't freeze the app.

### Failure reporting

45. As a user, I want a panel listing every Invalid Input, Detection Failure and Needs Review Page with its reason, so that I see all problems in one place.
46. As a user, I want a `report.txt` with the same list written to the output folder on export, so that I have a record of the batch.
47. As a user, I want a failure while rendering one Scan reported without stopping the export of the others, so that one bad Page doesn't lose the whole Document.
48. As a user, I want clear messages rather than crashes when something goes wrong, so that I can always tell what happened.

### Project and deliverables

49. As a developer, I want the processing pipeline in a plain Python package that never imports PySide6, so that it can be tested and evaluated without the GUI.
50. As a developer, I want the project managed with `uv` and a `pyproject.toml` on Python 3.12, so that the environment is reproducible.
51. As a developer, I want automated tests of the pipeline on synthetic images, so that changes don't silently break scanning.
52. As a user, I want a `README.md` explaining how to install and run QScan, so that anyone can use it.
53. As a reviewer, I want a `samples/` folder of input and output pairs, so that I can see the app's results without running it.
54. As a reviewer, I want a `DISCLOSURE.md` listing third-party code, pretrained models and AI help, so that the work's origin is transparent.

## Implementation Decisions

- **Two layers.** A processing package (OpenCV, NumPy, scikit-image, img2pdf) and a PySide6 GUI that sits on top of it. The processing package never imports PySide6.
- **Session interface: the only public face of the processing package.** It follows the workflow:
  - **load(paths)**: accepts files and folders, expands each folder to the images directly inside it, without going into subfolders (an assumption not settled in the grilling), applies EXIF rotation, and returns Captures in natural filename order plus a list of Invalid Inputs with reasons. Supported extensions are JPG/JPEG, PNG, BMP, TIFF/TIF and WEBP. A file is an Invalid Input if its extension is unsupported or its decoding fails.
  - **detect()**: returns a Page for each Capture, with four corners in Capture pixel coordinates, a Needs Review flag and a reason. A Detection Failure gives the whole image's corners with Needs Review set and the reason "Detection Failure". A Capture holds zero, one or two Pages in the model, but v1 produces exactly one.
  - **Edit operations**: set a Page's corners (which clears Needs Review), reset corners to the detected ones, rotate by ±90°, set the Document's default Scan Mode, set a Scan Mode override per Page, and reorder Pages.
  - **preview(page, max_size)**: returns a downscaled rendered Scan using the same pipeline, for interactive use.
  - **export(output_dir, progress, cancel)**: refuses an output folder that is the same as any Capture's folder. It renders each Scan at full resolution, writes each Scan (PNG for Black-and-White and Grayscale, JPEG at quality 95 for Colour), assembles the PDF with img2pdf from those exact files at 300 DPI, and writes `report.txt`. It never overwrites a file; names that collide get a numeric suffix. A failure on one Scan is reported and the export continues. Progress is reported through a callback, and cancellation through a token or flag the caller sets.
- **Rendering pipeline per Page**, in this order: perspective warp from the four corners, small automatic skew correction, any manual 90° rotation, illumination and shadow normalisation, noise reduction, contrast enhancement, sharpening, and conversion to the Scan Mode. Each stage uses one straightforward method in v1. Comparing alternatives is deferred (ticket 02). Stages should be internal functions with clear inputs and outputs, so that ticket 02 can swap them later, but they are not part of the public seam.
- **v1 Page detector**: one simple automatic detector, so the app works before ticket 02 picks the final method. It must return either four corners or "not found", never raise on a readable Capture.
- **Detect-then-render**: detection happens once per Capture. Previews are rendered at a downscaled size, and full-resolution rendering only happens on export.
- **Threading**: the GUI runs detection and export on a worker thread (QThread or equivalent) through the session interface, with progress and cancel connected to its callbacks. The processing package itself stays free of Qt.
- **GUI screens**: an open-files/folder action, a Page list with thumbnails and Needs Review highlighting that can be reordered by dragging, a Page editor with four draggable corner handles, a magnifier, a reset button, rotate buttons, a Scan Mode selector and a live preview, a Document default Scan Mode selector, a failure panel, and an export action with an output-folder picker, a progress bar and cancel.
- **report.txt**: one line per Invalid Input, Detection Failure, Needs Review Page and Scan rendering failure, giving the file name, the kind of problem and the reason.
- **Tooling**: `uv`, `pyproject.toml`, Python 3.12. Dependencies are PySide6, opencv-python (or opencv-python-headless for the package), NumPy, scikit-image, img2pdf and Pillow if needed for EXIF. pytest is a development dependency.
- **Deliverables**: `README.md`, `samples/` and `DISCLOSURE.md` live at the repo root, and `DISCLOSURE.md` is updated as dependencies and help are added.

## Testing Decisions

- **One seam: the session interface of the processing package.** All automated tests drive load, detect, edit, preview and export, and check only behaviour visible from outside. Rendering stages, the detector and threshold internals have no tests of their own. There are no automated GUI tests; the GUI is a thin layer checked by hand.
- **What makes a good test here**: it builds its input, runs the session, and checks observable results such as files on disk, returned corners, image properties and PDF structure. It never checks which algorithm ran or any intermediate image.
- **Synthetic fixtures** are generated in the tests, not stored as large binaries. One is a white page with dark text-like marks, warped by a known homography onto a cluttered, textured background, optionally with a shading gradient, noise and a small rotation. The known homography provides the ground-truth corners.
- **Behaviours under test**:
  - Loading: folders expand in natural order; unsupported and corrupt files become Invalid Inputs while valid files still load; EXIF rotation is applied.
  - Detection: corners lie within a pixel tolerance of the ground truth on the synthetic Page; a blank or featureless Capture gives a Detection Failure with whole-image corners and Needs Review.
  - Editing: setting corners clears Needs Review; reset restores the detected corners; rotating by 90° swaps the Scan's width and height; Scan Mode overrides beat the Document default; reordering changes the export order.
  - Rendering: a corrected Scan of the synthetic Page is upright, with leftover skew below a small threshold. Black-and-White output has exactly two values, Grayscale has one channel, and Colour has three. Shading is reduced, measured as lower variance in the background after enhancement.
  - Export: exporting to a Capture's folder is refused; Captures are byte-identical before and after; colliding names get suffixes; the PDF has its pages in Document order, sized to each Scan at 300 DPI; `report.txt` lists the expected failures; one failing Page doesn't stop the others; cancel stops the export cleanly.
- **Prior art**: none. The codebase is empty, so these tests set the pattern for later ones.

## Out of Scope

- Video input (`.scratch/later-versions/issues/01-video-input.md`).
- Choosing the final detection and enhancement methods, comparing them against a baseline, and pluggable stage comparison (`.scratch/later-versions/issues/02-pipeline-strategy.md`).
- Advanced features: curved-page dewarping, glare removal, two-page separation, blur detection, removal of blank and duplicate Pages, and automatic 90°/180° orientation detection (`.scratch/later-versions/issues/03-advanced-features.md`).
- The 50-image validation set, ground-truth annotation and evaluation metrics (`.scratch/later-versions/issues/04-validation-set.md`).
- The written report and the viva.
- HEIC input, PDF paper sizes (A4 or Letter), a command-line interface, and a mobile app.

## Further Notes

- Vocabulary follows `GLOSSARY.md`: Capture, Page, Scan, Scan Mode, Document, Invalid Input, Detection Failure, Needs Review.
- Grading assesses automatic results before manual correction, so the v1 detector matters even though its final method is deferred.
- Keeping the processing package free of the GUI is what lets ticket 04's evaluation script run the same pipeline headless later.
