#!/usr/bin/env python3
"""Repack unpacked JadeAudio JA11 sections back into a flashable .bin image."""

import argparse
import json
import struct
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Repack JA11 firmware sections into a .bin file.")
    parser.add_argument("extracted_dir", type=Path, help="Directory created by unpack_fw.py")
    parser.add_argument("output_bin", type=Path, help="Output firmware .bin path")
    args = parser.parse_args()

    manifest = json.loads((args.extracted_dir / "manifest.json").read_text(encoding="utf-8"))
    total_size = manifest["total_size"]
    image = bytearray(total_size)

    for sec in manifest["sections"]:
        start = int(sec["start"], 16)
        end = int(sec["end"], 16)
        blob = (args.extracted_dir / sec["file"]).read_bytes()
        expected = end - start
        if len(blob) != expected:
            raise ValueError(f"{sec['file']}: expected {expected} bytes, got {len(blob)}")
        image[start:end] = blob

    # Keep header Size field consistent with output length.
    struct.pack_into("<I", image, 0x1C, len(image))

    args.output_bin.parent.mkdir(parents=True, exist_ok=True)
    args.output_bin.write_bytes(image)
    print(f"Packed {len(image)} bytes -> {args.output_bin}")


if __name__ == "__main__":
    main()
