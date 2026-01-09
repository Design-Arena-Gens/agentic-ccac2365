from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class BotSettings:
    token: str
    prefix: str
    guild_ids: tuple[int, ...]
    activity: str
    status: str
    test_guild_id: int | None

    @classmethod
    def from_env(cls) -> "BotSettings":
        token = os.getenv("DISCORD_BOT_TOKEN", "").strip()
        if not token:
            raise ValueError(
                "DISCORD_BOT_TOKEN is not set. Provide your bot token as an environment variable."
            )

        prefix = os.getenv("DISCORD_BOT_PREFIX", "!").strip() or "!"
        guild_ids = _parse_int_list(os.getenv("DISCORD_BOT_GUILD_IDS", ""))
        activity = os.getenv("DISCORD_BOT_ACTIVITY", "Managing the server").strip()
        status = os.getenv("DISCORD_BOT_STATUS", "online").strip().lower()
        test_guild_id = _parse_optional_int(os.getenv("DISCORD_TEST_GUILD_ID"))

        return cls(
            token=token,
            prefix=prefix,
            guild_ids=guild_ids,
            activity=activity,
            status=status,
            test_guild_id=test_guild_id,
        )


def _parse_int_list(raw: str) -> tuple[int, ...]:
    values: list[int] = []
    for piece in raw.split(","):
        piece = piece.strip()
        if not piece:
            continue
        try:
            values.append(int(piece))
        except ValueError as exc:
            raise ValueError(
                "DISCORD_BOT_GUILD_IDS must be a comma-separated list of integers"
            ) from exc
    return tuple(values)


def _parse_optional_int(raw: str | None) -> int | None:
    if raw is None:
        return None
    raw = raw.strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError("DISCORD_TEST_GUILD_ID must be an integer") from exc
