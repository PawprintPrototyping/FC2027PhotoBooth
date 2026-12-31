from .peripherals.printer.printers import QL570
from .peripherals import camera
from .peripherals.button import Button
from .peripherals.ring_light import RingLight

import asyncio
import tbot

from .config import CONFIG

class Controller:
    def __init__(self):
        self._button = Button(button_pin=CONFIG.button_pin, led_pin=CONFIG.button_led_pin)
        self._ring_light = RingLight(num_leds=CONFIG.ring_light_leds)
        self._running = asyncio.Event()

    async def main_loop(self):
        self._running.set()
        while self._running.is_set():
            await self._button.unlock()
            if self._button.pressed():
                await self._button.lock()
                await self._ring_light.countdown(wait_seconds=3)
                await asyncio.sleep(0.25)
                await self._ring_light.all_on()
                images = await camera.take_photo(camera_nums=CONFIG.cameras)
                await self._ring_light.all_off()
                png_coro = camera.create_pngs(
                    photos=images,
                    save_location=camera.PHOTOS_LOCATION
                )
                gif_coro = camera.create_gif(
                    photos=images,
                    save_location=camera.PHOTOS_LOCATION
                )
                png_locations = await png_coro
                # TODO: start printing coro here
                gif_location = await gif_coro
                await tbot.send_photo(png_locations[0])
                await tbot.send_video(gif_location)
