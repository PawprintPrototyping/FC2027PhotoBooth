import asyncio

from gpiozero import LED

class Relay:

    def __init__(self, initial_state: bool, pin_number: int):
        self._state: bool = initial_state
        self._pin: LED = LED(pin_number) # LED is just the simplest primitive to work with here

    async def flip(self):
        await self.set(not self._state)

    async def set(self, value: bool):
        self._state = value
        if self._state:
            return self._pin.on()
        return self._pin.off()

    async def toggle(self, delay: int):
        await self.flip()
        await asyncio.sleep(delay)
        await self.flip()