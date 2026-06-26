import discord
from discord.ext import commands

from cogs.party import PartyCog


class DotaBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(
            command_prefix="!", intents=intents, status=discord.Status.invisible
        )

    async def setup_hook(self):
        """Called before the bot connects to Discord."""
        await self.add_cog(PartyCog())

    async def on_ready(self):
        """Called when bot successfully connects to Discord."""
        print(f"{self.user} has connected to Discord!")
        print(f"Bot status: {self.status}")
        print("------")

    async def on_message(self, message):
        """Listen for all messages in servers where the bot is present."""
        if message.author == self.user:
            return

        await self.process_commands(message)
