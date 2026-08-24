#include "hal.h"

int main(void) {
  sdl_hal_init(320, 240);
  lv_display_set_rotation(lv_display_get_default(), LV_DISPLAY_ROTATION_0);
  return 0;
}
