# 05: Export safety

**What to build:** Export protects the user's files. It refuses an output folder that is the same as any Capture's folder, never overwrites an existing file (a name that collides gets a numeric suffix), and leaves every Capture byte-for-byte identical. If one Scan fails to render, the failure is reported in the panel and in `report.txt`, and the remaining Scans and the PDF are still written.

**Blocked by:** 01 (Tracer bullet)

**Status:** ready-for-agent

- [ ] Choosing a Capture's folder as the output folder is refused with a clear message
- [ ] Exporting twice to the same folder keeps the first export's files, and the second export's files get suffixes
- [ ] Captures are byte-for-byte identical before and after loading, detecting and exporting
- [ ] A Scan that fails to render is reported, and the other Scans and the PDF are still produced
- [ ] Session tests cover each of the above
