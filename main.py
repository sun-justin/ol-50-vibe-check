#!/usr/bin/env python3
"""ol-50-vibe-check: write one line naming the vibe this codebase gives off."""
import os

ENTRY = "My codebase gives off 'Dave left in 2021 and took the map' energy: everything lives in utils_final_FINAL.py, and nobody has opened it since."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
