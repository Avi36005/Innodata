# Data quality audit (recomputed by `python -m ownership_factory.quality`)

Measured from the generated data itself; no model is involved.

| Measure | Level 0 · clean | Level 1 · dense | Level 2 · scanned page |
|---|---|---|---|
| Verified images at scale | 8,976 (all pixel-verified) | 9,000 (all pixel-verified) | 3,171 (all pixel-verified) |
| Cases (failed seeds) | 2,992 (8) | 3,000 (0) | 1,057 (143) |
| Distinct structures (topology signatures) | 121 | 2,777 | 1,006 |
| Entities per chart (mean / max) | 6.02 / 8 | 11.01 / 14 | 10.77 / 14 |
| Arrows per chart (mean / max) | 5.44 / 9 | 11.1 / 18 | 10.76 / 16 |
| Steps per answer path | 2: 3984 | 2: 1989, 3: 1654, 4: 357 | 2: 682, 3: 573, 4: 144 |
| Line crossings per chart (mean / max) | 0.95 / 4 | 1.81 / 9 | 2.78 / 13 |
| Route bends per chart (mean) | 0 | 21.15 | 22.33 |
| Charts with a reverse-reading trap | 0% | 28% | 24% |
| Charts with upstream owners of the source | 0% | 54% | 53% |
| Pixel-readback rejections during generation | 0 | 0 | 994 |
| Duplicate scenes / overlap with frozen sets | 0 / 0 | 0 / 0 | 0 / 0 |

Drawing statistics (crossings, bends) are measured on the frozen datasets, whose drawn geometry is stored; scene statistics are measured on every scale case.
