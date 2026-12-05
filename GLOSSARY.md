# QScan

A desktop document scanner that turns photographs of physical documents into clean, readable, geometrically corrected digital documents.

## Language

**Capture**:
One input photograph supplied by the user; it is never modified.
_Avoid_: Input image, photo, original

**Page**:
One physical sheet located inside a **Capture**. A **Capture** holds zero, one or two **Pages**.
_Avoid_: Sheet, document region

**Scan**:
The processed output image of one **Page**, rendered in one **Scan Mode**.
_Avoid_: Output, result, enhanced image

**Scan Mode**:
The rendering style of a **Scan**: Colour, Grayscale or Black-and-White.
_Avoid_: Filter, preset

**Document**:
An ordered list of **Scans**, exported as one multi-page PDF.
_Avoid_: File, PDF, batch

**Invalid Input**:
A file supplied as a **Capture** that cannot be read as an image.
_Avoid_: Bad file, corrupt input

**Detection Failure**:
A readable **Capture** in which no **Page** could be located.
_Avoid_: Empty capture, no-page error

**Needs Review**:
The state of a **Page** that the user must look at before export, for example after a **Detection Failure**.
_Avoid_: Flagged page, warning
