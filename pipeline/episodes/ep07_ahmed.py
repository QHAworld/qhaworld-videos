# Example episode file (Part 7). New episodes follow this shape; see RUNBOOK.md.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from legacy_ep03_07 import EPISODES
_e = EPISODES[7]
EP = dict(series_ur="احمد کی کہانی", series_en="AHMED'S STORY", slug="ahmed", number=7,
          next_ur=_e["next_ur"], next_en=_e["next_en"], follow="Follow for Part 8",
          end_line="اگلی قسط میں دیکھیے، " + _e["next_ur"], caption=_e["caption"], scenes=_e["scenes"])
