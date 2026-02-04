import discord
from discord.ext import commands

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

bot.run(MTM3MjUxMjA5MTYwMDA2MDQzNg.GCOBBG.2okeJfRe9D6PI8gBfv5f2ABKbib8GvGHq1PiB0)
