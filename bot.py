import discord
from discord.ext import commands
from api import get_data_from_api

intents = discord.Intents.default()
intents.message_content = True

LaninoAndElnina=commands.Bot(command_prefix="!", intents=intents)

@LaninoAndElnina.command()
async def start(ctx):
    await ctx.send("Elnina: Hola! Somos el clima. Lanino:Y siempre nos tenemos el uno al otro!")

@LaninoAndElnina.command()
async def clima(ctx, ciudad):
    data = get_data_from_api(ciudad)
    await ctx.send(f"Lanino: El pronóstico del clima de {ciudad} son unos. Elnina: {data}! Y perdón amor por interrumpirte. Lanino: Tranquila mi lluvia.")

LaninoAndElnina.run("TOKEN")