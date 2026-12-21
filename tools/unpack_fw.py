#!/usr/bin/env python3
"""Unpack JadeAudio JA11 (KT02H20B / KT_Helios_v1b) firmware into sections and C data files."""

import argparse
import json
import os
import struct
from pathlib import Path

BASE_ADDR = 0x00080000

CONFIG_DESCRIPTORS = [
    ("uac1_stereo_96k", 0x0CA04),
    ("uac1_stereo_192k", 0x0CAD4),
    ("uac1_duplex_96k", 0x0CBE0),
    ("uac1_duplex_192k", 0x0CD40),
    ("uac2_stereo_16b", 0x0CF08),
    ("uac2_duplex_16_32b", 0x0D02C),
    ("uac2_stereo_32b", 0x0D214),
    ("uac2_duplex_32b", 0x0D34C),
]

DEVICE_DESCRIPTORS = [
    ("dev_uac2_no_serial", 0x0D338),
    ("dev_uac1_no_serial", 0x0F7C0),
    ("dev_uac1_with_serial", 0x0F7D4),
    ("dev_uac2_with_serial", 0x0F7E8),
]

HID_REPORT_DESC_OFFSET = 0x0D538
HID_REPORT_DESC_LEN = 0x56

SECTIONS = [
    ("header.bin", 0x00000, 0x00050),
    ("config_block.bin", 0x01000, 0x01388),
    ("code.bin", 0x03000, 0x0C7B0),
    ("rodata_and_descriptors.bin", 0x0C7B0, 0x106F0),
]


def format_c_array(name: str, blob: bytes, per_line: int = 12) -> str:
    lines = [f"const uint8_t {name}[{len(blob)}] = {{"]
    for i in range(0, len(blob), per_line):
        chunk = blob[i : i + per_line]
        hex_str = ", ".join(f"0x{b:02x}" for b in chunk)
        lines.append(f"    {hex_str},")
    lines.append("};")
    return "\n".join(lines)


def parse_header(data: bytes) -> dict:
    magic = data[0x00:0x10].decode("ascii", "replace")
    chip = data[0x10:0x18].decode("ascii", "replace")
    size_tag = data[0x18:0x1C].decode("ascii", "replace")
    fw_size = struct.unpack_from("<I", data, 0x1C)[0]
    commit = data[0x20:0x30].rstrip(b"\x00").decode("ascii", "replace")
    date_ver = data[0x30:0x40].decode("ascii", "replace")
    entry_tag = data[0x40:0x44].decode("ascii", "replace")
    entry_addr, entry_param = struct.unpack_from("<II", data, 0x44)
    return {
        "magic": magic,
        "chip": chip,
        "size_tag": size_tag,
        "file_size": fw_size,
        "commit": commit,
        "date_ver": date_ver,
        "entry_tag": entry_tag,
        "entry_addr": f"0x{entry_addr:08x}",
        "entry_param": f"0x{entry_param:08x}",
    }


def parse_peq_bank(data: bytes, offset: int) -> dict:
    header0, header1 = struct.unpack_from("<II", data, offset)
    bands = []
    for i in range(5):
        btype, freq_hz, q_x1000, gain_x10_db = struct.unpack_from(
            "<HHHh", data, offset + 8 + i * 8
        )
        bands.append(
            {
                "band": i + 1,
                "type": btype,
                "freq_hz": freq_hz,
                "q": round(q_x1000 / 1000.0, 3),
                "q_raw": q_x1000,
                "gain_db": round(gain_x10_db / 10.0, 1),
                "gain_raw": gain_x10_db,
            }
        )
    return {"offset": f"0x{offset:05x}", "header0": header0, "header1": header1, "bands": bands}


def parse_config(data: bytes) -> dict:
    vid, pid = struct.unpack_from("<HH", data, 0x0116C)
    perf0, perf1 = struct.unpack_from("<II", data, 0x010E8)
    return {
        "tag": data[0x01000:0x01004].decode("ascii", "replace"),
        "version": data[0x01010:0x01020].rstrip(b"\x00").decode("ascii", "replace"),
        "build_date": data[0x01020:0x01030].rstrip(b"\x00").decode("ascii", "replace"),
        "build_time": data[0x01030:0x01040].rstrip(b"\x00").decode("ascii", "replace"),
        "commit": data[0x01040:0x01050].rstrip(b"\x00").decode("ascii", "replace"),
        "perf_cfg": [perf0, perf1],
        "usb_manufacturer": data[0x01100:0x01120].rstrip(b"\x00").decode("ascii", "replace"),
        "usb_product": data[0x01120:0x01140].rstrip(b"\x00").decode("ascii", "replace"),
        "usb_serial": data[0x01140:0x01160].rstrip(b"\x00").decode("ascii", "replace"),
        "usb_vid": f"0x{vid:04x}",
        "usb_pid": f"0x{pid:04x}",
        "sentinel": f"0x{struct.unpack_from('<I', data, 0x01384)[0]:08x}",
        "peq_banks": [
            parse_peq_bank(data, 0x01060),
            parse_peq_bank(data, 0x01090),
        ],
    }


def generate_usb_descriptors_c(data: bytes, out_path: Path) -> None:
    parts = [
        '/* Auto-generated from JadeAudio JA11 V2.2 firmware by tools/unpack_fw.py */',
        '#include "usb_descriptors.h"',
        "",
    ]
    for name, off in DEVICE_DESCRIPTORS:
        blob = data[off : off + 18]
        parts.append(f"/* Offset 0x{off:05x} (VA 0x{BASE_ADDR + off:08x}) */")
        parts.append(format_c_array(f"usb_{name}", blob))
        parts.append("")
    for name, off in CONFIG_DESCRIPTORS:
        total_len = struct.unpack_from("<H", data, off + 2)[0]
        blob = data[off : off + total_len]
        parts.append(f"/* Offset 0x{off:05x} (VA 0x{BASE_ADDR + off:08x}), wTotalLength={total_len} */")
        parts.append(format_c_array(f"usb_cfg_{name}", blob))
        parts.append("")
    hid = data[HID_REPORT_DESC_OFFSET : HID_REPORT_DESC_OFFSET + HID_REPORT_DESC_LEN]
    parts.append(f"/* Offset 0x{HID_REPORT_DESC_OFFSET:05x} (VA 0x{BASE_ADDR + HID_REPORT_DESC_OFFSET:08x}) */")
    parts.append(format_c_array("usb_hid_report_desc", hid))
    parts.append("")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(parts), encoding="utf-8")


def generate_config_block_c(data: bytes, out_path: Path) -> None:
    cfg = parse_config(data)
    lines = [
        '/* Auto-generated from JadeAudio JA11 V2.2 firmware by tools/unpack_fw.py */',
        '#include "config_block.h"',
        "",
        "const ja11_config_metadata_t g_ja11_default_config = {",
        f'    .version = "{cfg["version"]}",',
        f'    .build_date = "{cfg["build_date"]}",',
        f'    .build_time = "{cfg["build_time"]}",',
        f'    .commit = "{cfg["commit"]}",',
        f'    .perf_cfg = {{ {cfg["perf_cfg"][0]}, {cfg["perf_cfg"][1]} }},',
        f'    .usb_manufacturer = "{cfg["usb_manufacturer"]}",',
        f'    .usb_product = "{cfg["usb_product"]}",',
        f'    .usb_serial = "{cfg["usb_serial"]}",',
        f'    .usb_vid = {cfg["usb_vid"]},',
        f'    .usb_pid = {cfg["usb_pid"]},',
        f'    .end_sentinel = {cfg["sentinel"]},',
        "    .peq_banks = {",
    ]
    for bank in cfg["peq_banks"]:
        lines.append("        {")
        lines.append(f'            .enabled_mode = {bank["header0"]},')
        lines.append(f'            .reserved = {bank["header1"]},')
        lines.append("            .bands = {")
        for b in bank["bands"]:
            lines.append(
                f'                {{ .filter_type = {b["type"]}, .freq_hz = {b["freq_hz"]}, '
                f'.q_x1000 = {b["q_raw"]}, .gain_x10_db = {b["gain_raw"]} }}, '
                f'/* Band {b["band"]}: {b["freq_hz"]} Hz, Q={b["q"]}, {b["gain_db"]:+.1f} dB */'
            )
        lines.append("            },")
        lines.append("        },")
    lines.extend(["    },", "};", ""])
    lines.append("/* Raw 0x01000..0x01387 configuration block bytes */")
    lines.append(format_c_array("g_ja11_config_raw", data[0x01000:0x01388]))
    lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Unpack JadeAudio JA11 firmware binary.")
    parser.add_argument("firmware", type=Path, help="Path to JadeAudio_JA11_V2.2.bin")
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("extracted"),
        help="Output directory for raw binary slices and metadata JSON",
    )
    parser.add_argument(
        "--emit-c",
        action="store_true",
        help="Also regenerate src/usb_descriptors.c and src/config_block.c",
    )
    args = parser.parse_args()

    data = args.firmware.read_bytes()
    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    for fname, start, end in SECTIONS:
        (out_dir / fname).write_bytes(data[start:end])

    manifest = {
        "source_file": args.firmware.name,
        "total_size": len(data),
        "base_address": f"0x{BASE_ADDR:08x}",
        "header": parse_header(data),
        "config": parse_config(data),
        "sections": [
            {"file": fname, "start": f"0x{start:05x}", "end": f"0x{end:05x}", "size": end - start}
            for fname, start, end in SECTIONS
        ],
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")

    if args.emit_c:
        repo_root = Path(__file__).resolve().parent.parent
        generate_usb_descriptors_c(data, repo_root / "src" / "usb_descriptors.c")
        generate_config_block_c(data, repo_root / "src" / "config_block.c")

    print(f"Unpacked {len(data)} bytes into {out_dir}")
    if args.emit_c:
        print("Generated src/usb_descriptors.c and src/config_block.c")


if __name__ == "__main__":
    main()
