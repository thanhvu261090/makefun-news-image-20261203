"""Write the bundled front-page image to the grading output directory.

The entry image (a newspaper front page summing up Thursday 3 December
2026 world news) ships in this repository as entry.png. This program only
copies those exact bytes to MAKEFUN_OUTPUT_DIR/entry.png, after checking
the bundled file is a whole, in-limits image. Standard library only.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_png(blob):
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        fail("bundled file is not a PNG")
    offset = 8
    saw_iend = False
    width = height = None
    while offset + 8 <= len(blob):
        length = struct.unpack(">I", blob[offset:offset + 4])[0]
        kind = blob[offset + 4:offset + 8]
        end = offset + 12 + length
        if end > len(blob):
            fail("truncated PNG chunk")
        stored_crc = struct.unpack(">I", blob[offset + 8 + length:offset + 12 + length])[0]
        actual_crc = zlib.crc32(kind + blob[offset + 8:offset + 8 + length]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            fail(f"PNG chunk {kind!r} has a bad CRC")
        if kind == b"IHDR":
            width, height = struct.unpack(">II", blob[offset + 8:offset + 16])
        if kind == b"IEND":
            saw_iend = True
            if end != len(blob):
                fail("trailing bytes after PNG IEND")
            break
        offset = end
    if not saw_iend:
        fail("PNG has no IEND chunk")
    return width, height


def check_jpeg(blob):
    if blob[:2] != b"\xff\xd8":
        fail("bundled file is not a JPEG")
    if blob[-2:] != b"\xff\xd9":
        fail("JPEG is missing its end marker")
    pos = 2
    width = height = None
    while pos + 4 <= len(blob):
        if blob[pos] != 0xFF:
            fail("bad JPEG marker")
        marker = blob[pos + 1]
        if marker == 0xD9:
            break
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2
            continue
        size = struct.unpack(">H", blob[pos + 2:pos + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            height = struct.unpack(">H", blob[pos + 5:pos + 7])[0]
            width = struct.unpack(">H", blob[pos + 7:pos + 9])[0]
            break
        pos += 2 + size
    if width is None:
        fail("could not read JPEG dimensions")
    return width, height


def main():
    if not SOURCE.is_file():
        fail(f"bundled image not found: {SOURCE}")
    blob = SOURCE.read_bytes()
    if len(blob) > MAX_BYTES:
        fail(f"bundled image is {len(blob)} bytes, over the 1 MiB limit")
    if blob[:8] == b"\x89PNG\r\n\x1a\n":
        width, height = check_png(blob)
    elif blob[:2] == b"\xff\xd8":
        width, height = check_jpeg(blob)
    else:
        fail("bundled file is neither PNG nor JPEG")
    if width > MAX_SIDE or height > MAX_SIDE:
        fail(f"image is {width}x{height}, over the 1024x1024 limit")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(blob)
    written = target.read_bytes()
    if written != blob:
        fail("written file does not match the bundled image")
    if len(written) != len(blob):
        fail("written file size does not match the bundled image")

    digest = hashlib.sha256(blob).hexdigest()
    print(f"Wrote {target} ({len(blob)} bytes, {width}x{height}, sha256 {digest})")
    print(f"Source {SOURCE.name} verified identical (sha256 {digest})")


if __name__ == "__main__":
    main()
