from asyncio import Event

class Button:

    def __init__(self):
        self._ready: Event = Event()

    async def lock(self):
        self._ready.clear()

    async def unlock(self):
        self._ready.set()

    async def pressed(self):
        if self._ready:
            ... # TODO