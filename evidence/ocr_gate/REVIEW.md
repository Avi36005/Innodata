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

## 29 Nov 2026: new sets (hidden-stake probe v4, photographed pages v5 and a level-3 scale sample)

OCR runs on the raw image the model sees. For photographed pages the OCR boxes are mapped back to page coordinates
with the known capture geometry; for stained pages the hidden stake is excluded from the expected labels and the
gate reports `hidden_label_read` if OCR recovers it.

| Set | Images passed | Labels and names matched | Hidden stake read by OCR |
|---|---|---|---|
| dataset-v4 (hidden-stake probe, scanned) | 32/36 | 1,167/1,170 | **0 of 24 stained pages** |
| dataset-v5 (frozen phone photos) | 52/54 | 1,744/1,746 | — |
| scale-v3-L3 sample (100 cases, 300 photos) | 283/300 | 9,886/9,903 | — |

Review of the flagged images: every miss is a short single-digit stake ("4%", "6%", "7%", "9%") printed just above an
arrow, read by OCR as "4%%" or not detected. The crops (`flagged_crops_v4_v5.png`) show the labels are legible to a
person, so these are OCR misses, not rendering faults; the pixel readback (template matching) recovered every one of
them when the images were built. One v4 image had an extra "1 1" text read inside a route crossing (drawing noise).
