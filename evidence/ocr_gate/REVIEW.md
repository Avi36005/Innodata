# OCR gate review (PaddleOCR PP-OCRv5 mobile, final rules, re-scored from cached raw OCR)

| Frozen set | Images passed | Printed tokens read back |
|---|---|---|
| Level 0 (`dataset`) | 110 / 110 | 1,207 / 1,207 |
| Levels 1–2 (`dataset-v2`) | 105 / 108 | 3,058 / 3,060 |
| Compliance pack (`dataset-v3`) | 53 / 54 | 1,943 / 1,944 |
| **Total** | **268 / 272** | **6,208 / 6,211** |

The four flagged images were inspected by eye at 3× magnification (`flagged_crops.png`). All flagged text is
clearly legible; each flag is an OCR error, not a chart defect.

| Image | OCR flag | Inspection |
|---|---|---|
| L2:single_path:6100000 base | label 7% not detected | "7%" printed clearly above its arrowhead; the detector skipped a short isolated label |
| L2:single_path:6100001 base | label 80% not detected | "80%" printed clearly; same detector miss |
| P:no_path:7200020 rewire | read "7%%" | "7%" printed clearly; the arrowhead below was read as a second "%" |
| L1:single_path:5100002 rewire | stray "V7" | an arrowhead beside the label "16%" read as text; no stray text on the chart |

Decision:
- Images are kept.
- The gate rules are not loosened to hide these misses: they stay visible as reviewed exceptions.
- Pixel readback passed on all four, and the blind human readback kit covers human legibility separately.
