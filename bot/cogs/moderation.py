from __future__ import annotations

from datetime import datetime, timedelta

import discord
from discord import app_commands
from discord.ext import commands

from ..logging_config import get_logger

LOGGER = get_logger("bot", "moderation")


class Moderation(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(
        name="purge",
        description="Delete a number of messages from the current channel.",
    )
    @commands.has_permissions(manage_messages=True)
    async def purge(self, ctx: commands.Context, limit: int) -> None:
        deleted = await ctx.channel.purge(limit=limit + 1)
        await ctx.send(f"🧹 Deleted {len(deleted) - 1} messages.", delete_after=5)

    @app_commands.command(
        name="slowmode",
        description="Enable or disable slow mode in the current channel.",
    )
    @app_commands.describe(delay="Delay in seconds between messages (0 to disable)")
    async def slowmode(self, interaction: discord.Interaction, delay: int) -> None:
        if not interaction.channel or not isinstance(
            interaction.channel, discord.TextChannel
        ):
            await interaction.response.send_message(
                "This command only works in text channels.", ephemeral=True
            )
            return

        channel = interaction.channel
        await channel.edit(slowmode_delay=delay)
        if delay:
            await interaction.response.send_message(
                f"🐢 Slow mode set to {delay} seconds."
            )
        else:
            await interaction.response.send_message("🚀 Slow mode disabled.")

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        LOGGER.info("Member %s joined guild %s", member.id, member.guild.id)
        if member.guild.system_channel:
            embed = discord.Embed(
                title="Welcome!",
                description=f"Hey {member.mention}, welcome to {member.guild.name}!",
                color=discord.Color.green(),
                timestamp=datetime.utcnow(),
            )
            await member.guild.system_channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message) -> None:
        if message.author.bot:
            return
        if "http" in message.content and message.created_at < datetime.utcnow() - timedelta(hours=1):
            try:
                await message.add_reaction("🔗")
            except discord.HTTPException:
                LOGGER.debug("Failed to add link reaction in %s", message.channel.id)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Moderation(bot))
