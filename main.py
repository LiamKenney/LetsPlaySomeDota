import os
from dotenv import load_dotenv

from src.bot import DotaBot
from cogs.party import PartyCog

# Load environment variables from .env file
load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')
if not TOKEN:
    print("Error: DISCORD_TOKEN not found in .env file!")
    exit(1)

bot = DotaBot()
bot.run(TOKEN)
