#!/bin/sh
# west build -p always -b w5500_evb_pico2/rp2350a/m33_0 -- -DDTC_OVERLAY_FILE=boards/w5500_evb_pico.overlay
west build -p always -b w5500_evb_pico2/rp2350a/m33_0 .
