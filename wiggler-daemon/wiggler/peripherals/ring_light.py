import neopixel
import board
import asyncio

from neopixel import NeoPixel


class RingLight:

    def __init__(self, num_leds: int):
        self._num_leds = num_leds
        # Going to be a bit lazy and hardcode the pixel pin here, since not all pins can do it anyway
        self._pixels: neopixel.NeoPixel = NeoPixel(
            board.D18, self._num_leds, brightness=0.07, auto_write=False, pixel_order=neopixel.GRB
        )

    async def countdown(self, wait_seconds: int):
        # That wait_seconds is kind of just an approximation. It will always be a bit longer by maybe a second or two,
        # which is fine
        inter_pixel_wait_time = ((1/255) / self._num_leds) / wait_seconds
        # Fade the countdown LEDs opn over about the course of a second
        for led_value in range(0, 255):
            self._pixels.fill((led_value, led_value, led_value))
            self._pixels.show()
            await asyncio.sleep(1/255)
        # Slowly dim each consecutive LED as a countdown indicator
        for led in range(self._num_leds):
            for led_value in range(255, 0, -1):
                self._pixels[led] = (led_value, led_value, led_value)
                self._pixels.show()
                await asyncio.sleep(inter_pixel_wait_time)

    async def all_on(self):
        self._pixels.fill((255, 255, 255))
        self._pixels.show()

    async def all_off(self):
        self._pixels.fill((0, 0, 0))
        self._pixels.show()