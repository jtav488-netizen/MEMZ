import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='?', intents=intents)


@bot.event
async def on_ready():
    print(f'Conectado como {bot.user}')


def limpiar(texto):
    cambios = {'_': '__', '-': '--', ' ': '_', '?': '~q',
               '%': '~p', '#': '~h', '/': '~s', '\n': '~n'}
    return ''.join(cambios.get(c, c) for c in texto)


@bot.command()
async def meme(ctx, plantilla: str, arriba: str, abajo: str):
    """Crea un meme con tu texto."""
    url = f'https://api.memegen.link/images/{plantilla}/{limpiar(arriba)}/{limpiar(abajo)}.png'
    await ctx.send(url)


bot.run(TOKEN)
