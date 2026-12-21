#ifndef JA11_USB_DESCRIPTORS_H
#define JA11_USB_DESCRIPTORS_H

#include <stdint.h>

#define JA11_USB_VID      0x2972
#define JA11_USB_PID      0x0102
#define JA11_USB_BCD_DEV  0x0220

/* Device descriptors (18 bytes each) */
extern const uint8_t usb_dev_uac2_no_serial[18];
extern const uint8_t usb_dev_uac1_no_serial[18];
extern const uint8_t usb_dev_uac1_with_serial[18];
extern const uint8_t usb_dev_uac2_with_serial[18];

/* UAC1 configuration descriptors */
extern const uint8_t usb_cfg_uac1_stereo_96k[203];
extern const uint8_t usb_cfg_uac1_stereo_192k[273];
extern const uint8_t usb_cfg_uac1_duplex_96k[347];
extern const uint8_t usb_cfg_uac1_duplex_192k[460];

/* UAC2 configuration descriptors */
extern const uint8_t usb_cfg_uac2_stereo_16b[290];
extern const uint8_t usb_cfg_uac2_duplex_16_32b[488];
extern const uint8_t usb_cfg_uac2_stereo_32b[290];
extern const uint8_t usb_cfg_uac2_duplex_32b[488];

/* Combined Consumer Control + KT Micro vendor HID report descriptor */
extern const uint8_t usb_hid_report_desc[86];

#endif /* JA11_USB_DESCRIPTORS_H */
