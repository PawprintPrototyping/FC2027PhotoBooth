#!/bin/sh

# The version of OpenOCD that ships with the zephyr toolchain is too old to talk
# to the rp2350. You can talk to it with a locally installed version of OpenOCD
# instead

# https://docs.zephyrproject.org/latest/boards/wiznet/w5500_evb_pico2/doc/index.html#programming-and-debugging

west flash --openocd /usr/local/bin/openocd
