from __future__ import annotations

import typing

from attrs import define
from pathlib import Path

import json

@define
class Config:
    timezone: str
    telegram_api_key: str
    artifacts_location: Path
    channel_id: int
    cameras: typing.Tuple[int, ...]
    button_pin: int
    button_led_pin: int
    ring_light_leds: int


    @staticmethod
    def from_config_file(config_file: Path) -> Config:
        if not config_file.exists():
            raise FileNotFoundError(f"No config file at {config_file}")
        if config_file.is_dir():
            raise FileNotFoundError(f"Config file is a directory {config_file}")
        config_dict = json.loads(config_file.read_text())
        return Config(
            timezone=config_dict["timezone"],
            telegram_api_key=config_dict["telegram_bot_api_key"],
            artifacts_location=Path(config_dict["artifacts_location"]),
            channel_id=int(config_dict["channel_id"]),
            cameras=tuple([int(camera) for camera in config_dict["cameras"].split(",")]),
            button_pin=int(config_dict["button_pin"]),
            button_led_pin=int(config_dict["button_led_pin"]),
            ring_light_leds=int(config_dict["ring_light_leds"])
        )

CONFIG = Config.from_config_file(Path(__file__).parent.resolve()/ Path("config.json"))