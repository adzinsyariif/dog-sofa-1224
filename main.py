#!/usr/bin/env python3
"""Deliver the bundled entry image to /output/entry.png.

The artwork (a golden retriever sitting proudly in the remains of a sofa
cushion, halo crooked, one paw raised in denial) ships pre-rendered as
entry.png beside this script. This runner validates it — PNG signature,
1024x1024 IHDR dimensions, at most 1 MiB — then copies it to
/output/entry.png, creating /output when needed. If /output cannot be
written, it falls back to writing entry-output.png beside this script.
Standard library only; paths resolve relative to this file, never the cwd.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # 1 MiB
EXPECTED_SIZE = (1024, 1024)


def validate(png_path: Path) -> int:
    """Check signature, dimensions and size cap; return byte size."""
    data = png_path.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    # IHDR is the first chunk: 4-byte length, b'IHDR', then width/height.
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    return len(data)


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print(f"error: bundled image not found at {source}", file=sys.stderr)
        return 1
    try:
        size = validate(source)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    destination = Path("/output/entry.png")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
    except OSError:
        destination = here / "entry-output.png"
        shutil.copyfile(source, destination)

    print(f"wrote {destination} (1024x1024 PNG, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
