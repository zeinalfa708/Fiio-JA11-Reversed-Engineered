#ifndef JA11_HID_PROTOCOL_H
#define JA11_HID_PROTOCOL_H

#include <stdint.h>

/*
 * HID Report IDs decoded from usb_hid_report_desc (firmware offset 0x0d538).
 */
#define JA11_HID_REPORT_CONSUMER   0x01  /* Consumer Control (Usage Page 0x0C) */
#define JA11_HID_REPORT_VENDOR_K   0x4B  /* 'K' - Vendor Usage Page 0xFF01, 10B IN/OUT */
#define JA11_HID_REPORT_VENDOR_T   0x54  /* 'T' - Vendor Usage Page 0xFF01, 10B IN/OUT */
#define JA11_HID_REPORT_VENDOR_02  0x02  /* Vendor Usage Page 0xFF01, 20B IN/OUT */

/* Report 0x01 Consumer Control bit flags */
#define JA11_HID_KEY_VOL_UP        (1U << 0)  /* Usage 0xE9 */
#define JA11_HID_KEY_VOL_DOWN      (1U << 1)  /* Usage 0xEA */
#define JA11_HID_KEY_PLAY_PAUSE    (1U << 2)  /* Usage 0xCD */
#define JA11_HID_KEY_VOICE_CMD     (1U << 3)  /* Usage 0xCF */

#define JA11_HID_LEN_VENDOR_KT     10
#define JA11_HID_LEN_VENDOR_02     20

typedef struct {
    uint8_t report_id;
    uint8_t buttons;
} ja11_hid_consumer_report_t;

typedef struct {
    uint8_t report_id;
    uint8_t payload[JA11_HID_LEN_VENDOR_KT];
} ja11_hid_vendor_kt_report_t;

typedef struct {
    uint8_t report_id;
    uint8_t payload[JA11_HID_LEN_VENDOR_02];
} ja11_hid_vendor_02_report_t;

#endif /* JA11_HID_PROTOCOL_H */
