from __future__ import annotations

import logging
import os
from typing import Any


def setup_logging() -> None:
    level_name = os.getenv("DISCORD_BOT_LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    )

    logging.getLogger("discord").setLevel(logging.WARNING)


def get_logger(*name_parts: Any) -> logging.Logger:
    name = ".".join(str(part) for part in name_parts if part is not None)
    return logging.getLogger(name or "bot")
