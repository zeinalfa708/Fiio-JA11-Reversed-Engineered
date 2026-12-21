#ifndef JA11_APP_TASKS_H
#define JA11_APP_TASKS_H

#include <stdint.h>

/*
 * Headset connector types reported by bll_autop log strings:
 *   "D bll_autop eartp cfg is 3Pole"
 *   "D bll_autop eartp cfg is Ctia"
 *   "D bll_autop eartp cfg is Omtp"
 *   "D bll_autop eartp do not cfg"
 */
typedef enum {
    JA11_EAR_TYPE_UNCONFIGURED = 0,
    JA11_EAR_TYPE_3POLE        = 1,
    JA11_EAR_TYPE_CTIA         = 2,
    JA11_EAR_TYPE_OMTP         = 3,
} ja11_ear_type_t;

/*
 * Inline button events reported by bll_autop log strings.
 */
typedef enum {
    JA11_KEY_MIDDLE = 0,
    JA11_KEY_VOL_UP,
    JA11_KEY_VOL_DN,
    JA11_KEY_MUTE,
    JA11_KEY_INVALID,
    JA11_KEY_DEFAULT0,
} ja11_key_id_t;

typedef enum {
    JA11_GESTURE_SINGLE = 0,
    JA11_GESTURE_DOUBLE,
    JA11_GESTURE_TRIPLE,
    JA11_GESTURE_LONG,
    JA11_GESTURE_RELEASE1,
    JA11_GESTURE_RELEASE2,
    JA11_GESTURE_DEFAULT1,
} ja11_key_gesture_t;

/*
 * Firmware RTOS tasks identified from binary strings.
 */
void top_task(void *arg);   /* Autopilot / jack & button state machine / standby */
void usb_task(void *arg);   /* USB UAC1/UAC2 + HID stack (bll_auusb) */
void dac_task(void *arg);   /* Audio output path (bll_auout) */
void adc_task(void *arg);   /* Microphone input path (bll_auin) */
void eq_task(void *arg);    /* User 5-band parametric EQ manager */

/* Autopilot standby hooks (names preserved from binary log strings) */
void AUTOP_ActiveEnterStdbyFunc(void);
void AUTOP_ActiveExitStdbyFunc(void);

#endif /* JA11_APP_TASKS_H */
