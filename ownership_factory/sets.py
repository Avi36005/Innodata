"""Human-readable names for the frozen evaluation sets.

The on-disk IDs (kb1 ... kx1) stay neutral ON PURPOSE: a bundle ID that names its content can leak the item type
to whoever runs it (the leakage checker refused one such name, `heldout-v1`), and every sealed run ledger, run ID and
report fingerprint already uses these IDs. So the IDs never change; people read these names instead.
"""

SETS = {
    "kb1": {"name": "Set A", "title": "Level 0: plain arrow charts", "dataset": "dataset", "items": 21},
    "kb2": {"name": "Set B", "title": "Levels 1-2: group charts and scanned pages", "dataset": "dataset-v2", "items": 36},
    "kb3": {"name": "Set C", "title": "Compliance pack: threshold screen, largest owner, no-path", "dataset": "dataset-v3",
            "items": 18},
    "kb4": {"name": "Set D", "title": "Hidden-stake probe: stained scans (should say 'Cannot determine')",
            "dataset": "dataset-v4", "items": 18},
    "kb5": {"name": "Set E", "title": "Level 3: phone-photographed pages", "dataset": "dataset-v5", "items": 24},
    "kc1": {"name": "Controls A", "title": "Redraw and text-only controls for Set A", "dataset": "dataset", "items": 6},
    "kc2": {"name": "Controls B", "title": "Redraw and text-only controls for Set B", "dataset": "dataset-v2", "items": 12},
    "kc3": {"name": "Controls C", "title": "Redraw and text-only controls for Set C", "dataset": "dataset-v3", "items": 6},
    "kx1": {"name": "Set X", "title": "Graph extraction: chart to edge list", "dataset": "all frozen charts", "items": 48},
}


def label(bundle_id: str, short: bool = False) -> str:
    s = SETS.get(bundle_id)
    if s is None:
        return bundle_id
    return f"{s['name']} ({bundle_id})" if short else f"{s['name']} · {s['title']} ({bundle_id})"
