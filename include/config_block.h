#ifndef JA11_CONFIG_BLOCK_H
#define JA11_CONFIG_BLOCK_H

#include <stdint.h>

#define JA11_PEQ_BAND_COUNT  5
#define JA11_PEQ_BANK_COUNT  2

/*
 * Single parametric EQ band entry (8 bytes) observed at 0x01068 and 0x01098.
 */
typedef struct {
    uint16_t filter_type;  /* 0 = Peaking (inferred from default table) */
    uint16_t freq_hz;      /* Center frequency in Hz (1000, 2000, 5000, 8000, 10000) */
    uint16_t q_x1000;      /* Q factor scaled by 1000 (707 = 0.707) */
    int16_t  gain_x10_db;  /* Gain in 0.1 dB units (0 = 0.0 dB) */
} ja11_peq_band_t;

/*
 * 48-byte PEQ bank struct observed at 0x01060 and 0x01090.
 */
typedef struct {
    uint32_t        enabled_mode;
    uint32_t        reserved;
    ja11_peq_band_t bands[JA11_PEQ_BAND_COUNT];
} ja11_peq_bank_t;

/*
 * High-level parsed representation of the 0x01000..0x01387 configuration block.
 */
typedef struct {
    const char      *version;
    const char      *build_date;
    const char      *build_time;
    const char      *commit;
    uint32_t         perf_cfg[2];
    const char      *usb_manufacturer;
    const char      *usb_product;
    const char      *usb_serial;
    uint16_t         usb_vid;
    uint16_t         usb_pid;
    uint32_t         end_sentinel;
    ja11_peq_bank_t  peq_banks[JA11_PEQ_BANK_COUNT];
} ja11_config_metadata_t;

extern const ja11_config_metadata_t g_ja11_default_config;
extern const uint8_t g_ja11_config_raw[0x0388];

#endif /* JA11_CONFIG_BLOCK_H */
