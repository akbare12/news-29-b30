#!/usr/bin/env python3
"""Copy the bundled entry.png to the grader output directory (stdlib only)."""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
DST = os.path.join(OUT, "entry.png")

os.makedirs(OUT, exist_ok=True)
shutil.copyfile(SRC, DST)
print("copied entry.png to", DST)
# stdlib only on purpose: the grader runs with no third-party packages.
