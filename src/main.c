/*
 * Reconstructed firmware entry point for JadeAudio JA11 (KT02H20B).
 *
 * Image entry virtual address: 0x00083000 (file offset 0x03000).
 * Hardware platform:           KT_Helios_v1b / KT02H20B (Andes NDS32 core).
 */

#include "app_tasks.h"
#include "config_block.h"
#include "usb_descriptors.h"

int main(void)
{
    /*
     * Boot sequence (high-level reconstruction):
     *   1. Initialize KT02H20B clocks, SRAM, and flash configuration (0x01000)
     *   2. Create software timers: "api timer", "keys timer", "itrim timer"
     *   3. Spawn RTOS tasks:
     *        - top_task  (bll_autop)
     *        - usb_task  (bll_auusb)
     *        - dac_task  (bll_auout)
     *        - adc_task  (bll_auin)
     *        - eq_task   (user EQ manager)
     *   4. Start RTOS scheduler
     */
    (void)g_ja11_default_config;
    (void)usb_dev_uac2_no_serial;
    (void)usb_hid_report_desc;

    top_task(0);
    usb_task(0);
    dac_task(0);
    adc_task(0);
    eq_task(0);

    return 0;
}
