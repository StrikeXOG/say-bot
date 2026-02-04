import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user} is online")

@bot.command()
@commands.has_permissions(administrator=True)
async def say(ctx, *, message):
    await ctx.send(message)
    await ctx.message.delete()

bot.run(os.environ["TOKEN"])
