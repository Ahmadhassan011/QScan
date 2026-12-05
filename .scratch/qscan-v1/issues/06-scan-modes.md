# 06: Scan Modes

**What to build:** The user picks a default Scan Mode for the Document (Colour, Grayscale or high-contrast Black-and-White) and can override it for any single Scan. Black-and-White and Grayscale Scans are saved as PNG, and Colour Scans as JPEG at quality 95. The PDF embeds those exact files without re-encoding them.

**Blocked by:** 01 (Tracer bullet)

**Status:** ready-for-agent

- [ ] A Document default Scan Mode selector and a Scan Mode override per Scan are available in the window
- [ ] An override takes priority over the Document default
- [ ] Black-and-White output has exactly two values, Grayscale has one channel, and Colour has three
- [ ] Each Scan's file format follows its Scan Mode (PNG or JPEG at quality 95)
- [ ] The PDF embeds the Scan files without re-encoding them
- [ ] Session tests cover the default, overrides, output properties and file formats
