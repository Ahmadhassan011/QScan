# 02: Folders, formats and Invalid Inputs

**What to build:** The user can open several files or a whole folder. Captures appear in natural filename order. JPG/JPEG, PNG, BMP, TIFF/TIF and WEBP are accepted, with EXIF rotation applied on load. Any unsupported or unreadable file becomes an Invalid Input with a reason, and the batch continues. A failure panel lists every Invalid Input, and export writes the same list to `report.txt` in the output folder. A folder is expanded to the images directly inside it, not those in subfolders.

**Blocked by:** 01 (Tracer bullet)

**Status:** done

- [x] Opening a folder loads its images in natural order (`img2` before `img10`) and ignores subfolders
- [x] All five formats load, and an image with an EXIF rotation tag is loaded upright
- [x] Unsupported extensions and corrupt image files become Invalid Inputs with reasons, while the valid files in the same batch still load
- [x] The failure panel lists each Invalid Input with its file name and reason
- [x] Export writes `report.txt` with one line per Invalid Input, and every valid Capture produces a Scan and a page in the PDF
- [x] Session tests cover folder expansion and order, EXIF rotation, and Invalid Input handling
