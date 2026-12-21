#ifndef JA11_FIRMWARE_HEADER_H
#define JA11_FIRMWARE_HEADER_H

#include <stdint.h>

#define JA11_FLASH_BASE_ADDR   0x00080000UL
#define JA11_CODE_LOAD_ADDR    0x00083000UL
#define JA11_FILE_CODE_OFFSET  0x00003000UL
#define JA11_CONFIG_OFFSET     0x00001000UL
#define JA11_CONFIG_SIZE       0x00000388UL
#define JA11_CONFIG_SENTINEL   0x12345678UL

#define JA11_HEADER_MAGIC      "KT_Helios_v1b___"
#define JA11_CHIP_ID           "KT02H20B"

#if defined(__GNUC__) || defined(__clang__)
#define JA11_PACKED __attribute__((packed))
#else
#define JA11_PACKED
#endif

/*
 * Exact 0x50-byte firmware container header at file offset 0x00000.
 */
typedef struct JA11_PACKED {
    char     magic[16];      /* 0x00: "KT_Helios_v1b___" */
    char     chip_id[8];     /* 0x10: "KT02H20B" */
    char     size_tag[4];    /* 0x18: "Size" */
    uint32_t file_size;      /* 0x1C: Total image size in bytes (LE) */
    char     commit[16];     /* 0x20: Git commit hash (null-padded) */
    char     date_ver[16];   /* 0x30: Packager date/version e.g. "2025-06-30 V:1.0" */
    char     entry_tag[4];   /* 0x40: "ENTY" */
    uint32_t entry_addr;     /* 0x44: Load/entry virtual address (0x00083000) */
    uint32_t entry_param;    /* 0x48: Secondary entry parameter (0x0001d188) */
    uint32_t reserved;       /* 0x4C: 0x00000000 */
} ja11_fw_header_t;

#endif /* JA11_FIRMWARE_HEADER_H */
