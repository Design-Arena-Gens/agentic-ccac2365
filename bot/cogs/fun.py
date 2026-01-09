from __future__ import annotations

import random

import discord
from discord import app_commands
from discord.ext import commands

RESPONSES = [
    "Absolutely!",
    "Probably not.",
    "It's certain.",
    "Ask again later…",
    "Better not tell you now.",
    "Doubtful.",
]


class Fun(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.hybrid_command(name="coinflip", description="Flip a virtual coin.")
    async def coinflip(self, ctx: commands.Context) -> None:
        await ctx.reply(random.choice(["Heads", "Tails"]))

    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question.")
    @app_commands.describe(question="The question you want to ask")
    async def eight_ball(
        self,
        interaction: discord.Interaction,
        question: str,
    ) -> None:
        embed = discord.Embed(
            title="🎱 The Magic 8-Ball",
            description=f"**Question:** {question}\n**Answer:** {random.choice(RESPONSES)}",
            color=discord.Color.purple(),
        )
        await interaction.response.send_message(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Fun(bot))
