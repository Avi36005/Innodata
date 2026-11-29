# Rebuild log

## 2026-11-28 · dataset-v2 / kb2 / scale-v2: renderer 2.1 → 2.2 (before any model saw them)

- **Found by:** visual inspection of the difficulty-ladder gallery. In `L1:single_path:5100002` (rewire,
  offline partition) a rerouted arrow ran as a 2-px slanted line through another entity's box
  (Ulmo).
- **Audit of all 108 frozen v2 images:**
  - 2 slanted segments, both in rewired routes:
    - `L1:single_path:5100002` (offline; crosses a box);
    - `L2:two_path_total:6200002` (held-out; 1-px slant, crosses nothing).
  - 1 route through a box.
- **Root cause:** an "almost straight" rewire route was drawn from the owner's port to the entity's
  port without forcing a common x. The geometry check assumed axis-aligned segments, and the pixel
  tracer followed the line through the box it was drawn over.
- **Fixes:**
  1. Rewired straight routes are forced exactly vertical.
  2. Exact segment-versus-rectangle test plus a `non_orthogonal_segment` rejection.
  3. The tracer reports `route_through_box`.
  4. Regression tests `test_trap_route_through_box` and `test_trap_slanted_route`.
- **Action:**
  - The 2.1 artifacts were deleted unused. The 2.1 manifest and the unused kb2 mapping are kept
    here.
  - dataset-v2, kb2, the human-readback kit and the scale-v2 sets were rebuilt under 2.2.
  - No model reply or human answer existed for any 2.1 artifact.
