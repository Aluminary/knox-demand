"""Apply the corrected descriptions for the six live pages fixed in batch 72."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from build_batch72 import DESCRIPTIONS, ROOT, set_description

for f in ["page04-hvac-filter.html", "page19-garden-bed.html", "page60_hvac-security-system.html"]:
    set_description(os.path.join(ROOT, f), DESCRIPTIONS[f])
    print("updated", f, len(DESCRIPTIONS[f]))