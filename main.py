#!/usr/bin/env python3
"""Runner for the dog-sofa entry.

The finished artwork is shipped as ``entry.png`` next to this file.
Running the script checks that image (PNG signature, 1024x1024 IHDR,
at most 1 MiB) and delivers a copy to ``/output/entry.png``, creating
``/output`` if needed, so the grader can pick it up from the standard
location. If ``/output`` is not writable, the copy lands beside this
script as ``entry-output.png`` instead. Everything is standard
library, and every path is anchored to this script's own directory
rather than the caller's cwd.
"""

import shutil
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
SIZE_LIMIT = 1 << 20  # 1 MiB
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
OUTPUT_PATH = Path("/output/entry.png")


def check_image(path):
    """Validate the PNG at *path*; return its size in bytes.

    Raises ValueError with a human-readable reason when the file is
    oversized, is not really a PNG, or has the wrong dimensions.
    """
    blob = path.read_bytes()
    if len(blob) > SIZE_LIMIT:
        raise ValueError(
            "entry.png is %d bytes, over the %d-byte (1 MiB) limit"
            % (len(blob), SIZE_LIMIT)
        )
    if blob[:8] != PNG_MAGIC:
        raise ValueError("entry.png does not start with the PNG signature")
    if len(blob) < 24:
        raise ValueError(
            "entry.png is only %d bytes, too short to hold a PNG header"
            % len(blob)
        )
    # The first chunk must be IHDR; width and height are the two
    # big-endian 32-bit integers right after the chunk type.
    if blob[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR header chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if width != WANT_WIDTH or height != WANT_HEIGHT:
        raise ValueError(
            "entry.png is %dx%d, expected %dx%d"
            % (width, height, WANT_WIDTH, WANT_HEIGHT)
        )
    return len(blob)


def deliver(source, script_dir):
    """Copy *source* to /output, falling back beside the script.

    Returns the path actually written.
    """
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, OUTPUT_PATH)
        return OUTPUT_PATH
    except OSError as primary_error:
        fallback = script_dir / "entry-output.png"
        try:
            shutil.copyfile(source, fallback)
        except OSError as fallback_error:
            raise OSError(
                "could not write %s (%s) or fallback %s (%s)"
                % (OUTPUT_PATH, primary_error, fallback, fallback_error)
            ) from fallback_error
        return fallback


def main():
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.png"
    if not source.is_file():
        print("missing bundled image: %s" % source, file=sys.stderr)
        return 1
    try:
        size = check_image(source)
    except ValueError as problem:
        print("invalid entry image: %s" % problem, file=sys.stderr)
        return 1
    try:
        written = deliver(source, script_dir)
    except OSError as problem:
        print("could not deliver entry image: %s" % problem, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, %dx%d PNG)" % (written, size, WANT_WIDTH, WANT_HEIGHT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
