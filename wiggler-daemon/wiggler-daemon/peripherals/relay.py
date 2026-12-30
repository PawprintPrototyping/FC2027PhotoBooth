class Relay:

    def __init__(self, initial_state: bool):
        # True is a relay that is normally closed (1). False is a relay that is normally open (0)
        self._state = initial_state

    async def flip(self):
        await self.set(not self._state)

    async def set(self, value: bool):
        self._state = value
        ...

    async def toggle(self, delay: int):
        ...