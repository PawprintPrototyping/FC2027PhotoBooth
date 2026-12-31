from asyncio import Event
from gpiozero import LED, Button as GPZButton

class Button:

    def __init__(self, button_pin: int, led_pin: int):
        self._ready: Event = Event()
        self._ready.clear()
        # Set up a button that's pulled up and triggers when shorted low
        self._button: GPZButton = GPZButton(pin=button_pin, pull_up=True, active_state=False)
        # The pin here drives a CE pin on an external LED driver: trying to drive an LED directly over the RPi's GPIO
        # over a several foot long wire is going to be extremely problematic. CE is active high, which is reversed
        # from how CE usually works (confirmed on the cn5711 datasheet)
        self._led_enable: LED = LED(pin=led_pin)
        self._led_enable.off()

    async def lock(self):
        self._ready.clear()
        self._led_enable.off()

    async def unlock(self):
        self._ready.set()
        self._led_enable.on()

    async def pressed(self):
        if self._ready.is_set():
            if bool(self._button.value):
                await self.lock()
                return True
        return False
