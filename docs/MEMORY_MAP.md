# Memory Map & Binary Layout (`JadeAudio_JA11_V2.2.bin`)

* **Total size:** `67,312` bytes (`0x106f0`)
* **Flash base virtual address:** `0x00080000`
* **Encryption:** None (overall entropy `5.87` bits/byte)

| File Offset | Virtual Address | Size | Description |
| :--- | :--- | :--- | :--- |
| `0x00000–0x0004f` | `0x00080000–0x0008004f` | `0x0050` | Firmware header (`KT_Helios_v1b___`, `KT02H20B`, `Size`, commit, date, `ENTY`) |
| `0x00050–0x00fff` | `0x00080050–0x00080fff` | `0x0fb0` | Zero padding |
| `0x01000–0x01387` | `0x00081000–0x00081387` | `0x0388` | Config block (`REG:`, version, 2×5-band PEQ, `PerfCfg:`, USB IDs/strings, `1***`, sentinel `0x12345678`) |
| `0x01388–0x02fff` | `0x00081388–0x00082fff` | `0x1c78` | Zero padding |
| `0x03000–0x0c7af` | `0x00083000–0x0008c7af` | `0x97b0` | Executable NDS32 machine code (entry at `0x00083000`) |
| `0x0c7b0–0x0c9ff` | `0x0008c7b0–0x0008c9ff` | `0x0250` | Task strings (`eq_task`, `usb_task`, `api timer`) & sample-rate table `(48k, 96k, 192k, 384k)` |
| `0x0ca00–0x0d5d3` | `0x0008ca00–0x0008d5d3` | `0x0bd4` | USB UAC1/UAC2 config, device, HID report (`0x0d538`, 86B), and string descriptors |
| `0x0d5d4–0x0fa3b` | `0x0008d5d4–0x0008fa3b` | `0x2468` | `adc_task` / `dac_task` / `top_task` / `bll_autop` strings & DSP tables |
| `0x0fa3c–0x0fa8b` | `0x0008fa3c–0x0008fa8b` | `0x0050` | Mirrored `1***` config block |
| `0x0fa8c–0x106ef` | `0x0008fa8c–0x000906ef` | `0x0c64` | Additional lookup/EQ coefficient tables |

## USB Descriptors

### Device Descriptors (18 bytes each, VID `0x2972`, PID `0x0102`, `bcdDevice 0x0220`)
* `0x0d338` — UAC2 (`bcdUSB 0201`, IAD `ef/02/01`), no serial
* `0x0f7e8` — UAC2 (`bcdUSB 0201`, IAD `ef/02/01`), with serial
* `0x0f7c0` — UAC1 (`bcdUSB 0200`), no serial
* `0x0f7d4` — UAC1 (`bcdUSB 0200`), with serial

### HID Report Descriptor (`0x0d538`, 86 bytes)
* **Report ID `0x01`** (Consumer Control, Usage Page `0x0C`): Vol Up (`0xE9`), Vol Down (`0xEA`), Play/Pause (`0xCD`), Voice Command (`0xCF`), 4-bit padding
* **Report ID `0x4B` (`'K'`)** (Vendor Usage Page `0xFF01`): 10-byte IN, 10-byte OUT
* **Report ID `0x54` (`'T'`)** (Vendor Usage Page `0xFF01`): 10-byte IN, 10-byte OUT
* **Report ID `0x02`** (Vendor Usage Page `0xFF01`): 20-byte IN, 20-byte OUT
