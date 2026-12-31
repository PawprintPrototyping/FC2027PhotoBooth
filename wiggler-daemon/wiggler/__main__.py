import asyncio

from .controller import Controller

controller = Controller()

asyncio.run(controller.main_loop())