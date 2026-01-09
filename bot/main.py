from __future__ import annotations

import asyncio
from typing import Iterable

import discord
from discord.ext import commands
from dotenv import load_dotenv

from .config import BotSettings
from .logging_config import get_logger, setup_logging

LOGGER = get_logger("bot", "main")
COGS: Iterable[str] = (
    "bot.cogs.core",
    "bot.cogs.moderation",
    "bot.cogs.fun",
)


def create_bot(settings: BotSettings) -> commands.Bot:
    intents = discord.Intents.default()
    intents.message_content = True
    intents.members = True

    bot = commands.Bot(
        command_prefix=commands.when_mentioned_or(settings.prefix),
        intents=intents,
        strip_after_prefix=True,
    )

    @bot.event
    async def on_ready() -> None:
        LOGGER.info("Logged in as %s (%s)", bot.user, bot.user and bot.user.id)
        if settings.activity:
            activity = discord.Activity(
                type=discord.ActivityType.playing,
                name=settings.activity,
            )
            await bot.change_presence(
                status=_parse_status(settings.status),
                activity=activity,
            )

    return bot


async def load_cogs(bot: commands.Bot) -> None:
    for cog_path in COGS:
        try:
            await bot.load_extension(cog_path)
            LOGGER.info("Loaded extension %s", cog_path)
        except Exception:  # pragma: no cover - logged for debugging
            LOGGER.exception("Failed to load extension %s", cog_path)


async def start_bot() -> None:
    setup_logging()
    load_dotenv()

    settings = BotSettings.from_env()
    bot = create_bot(settings)

    await load_cogs(bot)

    kwargs = {}
    if settings.guild_ids:
        kwargs["guilds"] = [discord.Object(id=gid) for gid in settings.guild_ids]
        LOGGER.info("Restricting slash commands to guilds: %s", settings.guild_ids)

    if settings.test_guild_id:
        test_guild = discord.Object(id=settings.test_guild_id)
        bot.tree.copy_global_to(guild=test_guild)
        await bot.tree.sync(guild=test_guild)
        LOGGER.info("Synced test guild %s", settings.test_guild_id)

    await bot.start(settings.token, reconnect=True)


def _parse_status(status: str) -> discord.Status:
    return {
        "idle": discord.Status.idle,
        "dnd": discord.Status.dnd,
        "invisible": discord.Status.invisible,
        "offline": discord.Status.invisible,
    }.get(status, discord.Status.online)


def main() -> None:
    try:
        asyncio.run(start_bot())
    except KeyboardInterrupt:
        LOGGER.info("Bot shutdown requested by user.")


if __name__ == "__main__":
    main()
