#!/usr/bin/env python3
"""news-image-20261129 entrypoint (Python 3.13, standard library only).

The finished image is the entry.png beside this file; this program copies
it to the output directory. It draws nothing and fetches nothing, so the
two runs the grader does write the same bytes.

Local run:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"

OUT.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, OUT)
print(f"copied {SRC.name} ({SRC.stat().st_size:,} bytes) -> {OUT}", file=sys.stderr)


def picture_refusals(path, max_bytes, max_width, max_height):
    """Each gate limit the picture at `path` is past, one line each."""
    data = path.read_bytes()
    head = data[:24]
    size = None
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        size = (int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big"))
    found = []
    if len(data) > max_bytes:
        found.append(f"picture cap: {path.name} is {len(data):,} bytes (max {max_bytes:,})")
    if size is None:
        found.append(f"picture: {path.name} is neither a PNG nor a JPEG whose size can be read")
    elif size[0] > max_width or size[1] > max_height:
        found.append(f"picture cap: {path.name} is {size[0]}x{size[1]} pixels (max {max_width}x{max_height})")
    if not found:
        return []
    facts = f"{len(data):,} bytes" + (f", {size[0]}x{size[1]} pixels" if size else "")
    return [f"main.py: copied {path.name} ({facts}), but the gate refuses it:", *[f"  {f}" for f in found]]


# Gate limits, checked locally so a bad picture is caught before submit
# (the gate itself refuses it; this program copies it either way).
for line in picture_refusals(SRC, max_bytes=1_048_576, max_width=1024, max_height=1024):
    print(line, file=sys.stderr)
