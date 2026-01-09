from __future__ import annotations

import platform
import time
from datetime import datetime

import discord
from discord import app_commands
from discord.ext import commands

from ..logging_config import get_logger

LOGGER = get_logger("bot", "core")


class Core(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot
        self._launch_time = time.time()

    @commands.hybrid_command(name="ping", description="Check if the bot is responsive.")
    async def ping(self, ctx: commands.Context) -> None:
        latency_ms = self.bot.latency * 1000
        await ctx.reply(f"🏓 Pong! Latency: {latency_ms:.1f} ms")

    @commands.hybrid_command(name="sync", description="Sync slash commands to Discord.")
    @commands.has_permissions(administrator=True)
    async def sync(self, ctx: commands.Context) -> None:
        if not ctx.guild:
            await ctx.reply("This command can only be used in a server.")
            return
        synced = await self._sync_guild_commands(ctx.guild)
        await ctx.reply(f"Synced {synced} slash command(s) to this guild.")

    @app_commands.command(name="info", description="Display bot and server information.")
    async def info(self, interaction: discord.Interaction) -> None:
        assert interaction.guild is not None

        guild = interaction.guild
        embed = discord.Embed(
            title=f"Info for {guild.name}",
            color=discord.Color.blurple(),
            timestamp=datetime.utcnow(),
        )
        embed.add_field(name="Members", value=str(guild.member_count))
        embed.add_field(name="Latency", value=f"{self.bot.latency * 1000:.1f} ms")
        embed.add_field(name="Python", value=platform.python_version())
        embed.add_field(name="discord.py", value=discord.__version__)
        embed.add_field(name="Uptime", value=self._format_uptime())
        embed.set_footer(text=f"Requested by {interaction.user.display_name}")

        await interaction.response.send_message(embed=embed)

    async def cog_load(self) -> None:
        LOGGER.info("Core cog loaded.")

    async def _sync_guild_commands(self, guild: discord.Guild) -> int:
        LOGGER.info("Syncing application commands for guild %s", guild.id)
        commands_synced = await self.bot.tree.sync(guild=guild)
        return len(commands_synced)

    def _format_uptime(self) -> str:
        seconds = int(time.time() - self._launch_time)
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        days, hours = divmod(hours, 24)
        parts = []
        if days:
            parts.append(f"{days}d")
        if hours:
            parts.append(f"{hours}h")
        if minutes:
            parts.append(f"{minutes}m")
        parts.append(f"{seconds}s")
        return " ".join(parts)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Core(bot))
