"""Before a push: replace absolute home-directory paths in evidence logs with '~' (no personal paths in the repo)."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
pat = re.compile(r"/Users/[^/\s\"']+|/home/[^/\s\"']+")
n = 0
for p in list((ROOT / "evidence").rglob("*.log")) + list((ROOT / "evidence").rglob("*.txt")):
    t = p.read_text(errors="replace")
    u = pat.sub("~", t)
    if u != t:
        p.write_text(u)
        n += 1
print(f"redacted home paths in {n} file(s)")
