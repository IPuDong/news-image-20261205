#!/usr/bin/env python3
"""Make.fun bounty entry: "Sum up 5 December's world news in one image".

Writes the bundled 5 December 2026 world-news front-page image
(entry.png, next to this script) to the output directory given by the
MAKEFUN_OUTPUT_DIR environment variable (default /output) as entry.png.

The program is fully deterministic and offline: it copies the bundled
image byte-for-byte, verifies the written file against the bundled one
with SHA-256, and refuses to write output larger than 1 MiB
(1,048,576 bytes).

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import sys
from pathlib import Path

SOURCE_FILENAME = "entry.png"
OUTPUT_FILENAME = "entry.png"
MAX_OUTPUT_BYTES = 1_048_576  # 1 MiB hard limit for the entry image


def sha256_of(path: Path) -> str:
    """Return the hex SHA-256 digest of a file's bytes."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / SOURCE_FILENAME
    if not source.is_file():
        print(f"error: bundled image not found: {source}", file=sys.stderr)
        return 1

    source_size = source.stat().st_size
    if source_size > MAX_OUTPUT_BYTES:
        print(
            f"error: bundled image is {source_size} bytes, "
            f"which exceeds the {MAX_OUTPUT_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {output_dir}: {exc}", file=sys.stderr)
        return 1

    output = output_dir / OUTPUT_FILENAME
    expected_sha256 = sha256_of(source)

    # Write the image byte-for-byte and verify it on disk.
    data = source.read_bytes()
    if len(data) != source_size:
        print("error: bundled image changed while reading", file=sys.stderr)
        return 1
    if len(data) > MAX_OUTPUT_BYTES:
        print(
            f"error: output would be {len(data)} bytes, "
            f"exceeding the {MAX_OUTPUT_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1
    output.write_bytes(data)

    actual_sha256 = sha256_of(output)
    actual_size = output.stat().st_size
    if actual_size > MAX_OUTPUT_BYTES:
        print(
            f"error: written output is {actual_size} bytes, "
            f"exceeding the {MAX_OUTPUT_BYTES}-byte limit",
            file=sys.stderr,
        )
        return 1
    if actual_sha256 != expected_sha256 or actual_size != source_size:
        print(
            f"error: verification failed for {output}: "
            f"expected sha256 {expected_sha256} ({source_size} bytes), "
            f"got sha256 {actual_sha256} ({actual_size} bytes)",
            file=sys.stderr,
        )
        return 1

    print(
        f"Wrote {output} ({actual_size} bytes, "
        f"sha256 {actual_sha256}) — verified byte-identical to the bundled image, "
        f"under the {MAX_OUTPUT_BYTES}-byte limit."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
