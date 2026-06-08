import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _as_bool(name, default):
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv("BASE_URL", "https://www.saucedemo.com")
    headless: bool = _as_bool("HEADLESS", True)
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))
    viewport_width: int = int(os.getenv("VIEWPORT_WIDTH", "1366"))
    viewport_height: int = int(os.getenv("VIEWPORT_HEIGHT", "768"))


settings = Settings()
