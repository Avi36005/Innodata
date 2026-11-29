"""Filesystem locations. Everything is relative to the repository root (no personal paths)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONTS = ASSETS / "fonts"
FONT_NAME = str(FONTS / "IBMPlexSans-SemiBold.ttf")
FONT_LABEL = str(FONTS / "IBMPlexSans-SemiBold.ttf")
FONT_LEGEND = str(FONTS / "IBMPlexSans-Regular.ttf")
DATA = ROOT / "data"  # generated, reproducible (gitignored except the release snapshot)
EVIDENCE = ROOT / "evidence"  # frozen manifests, blind bundles, raw replies, scores
WEB = ROOT / "web"
