import discord
import requests
import random
from discord.ext import commands
from dotenv import load_dotenv
import os
load_dotenv()
token = os.getenv("DISCORD_TOKEN")
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()
async def reciclaje(ctx):
    img_name = "reciclar.png"    
    with open(f'Environment/{img_name}', 'rb') as f:
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

@bot.command()
async def clasificar(ctx):
    embed = discord.Embed(
        title="♻️ Clasificación de residuos",
        description="Consulta dónde debes depositar cada tipo de residuo:",
        color=discord.Color.green()
    )

    embed.add_field(
        name="🔵 Contenedor azul — Papel y cartón",
        value="Periódicos, revistas, cajas de cartón, folios y bolsas de papel.",
        inline=False
    )

    embed.add_field(
        name="🟡 Contenedor amarillo — Envases",
        value="Botellas de plástico, latas, briks, bolsas y envases metálicos.",
        inline=False
    )

    embed.add_field(
        name="🟢 Contenedor verde — Vidrio",
        value="Botellas, frascos y tarros de vidrio. No depositar espejos, vasos ni cerámica.",
        inline=False
    )

    embed.add_field(
        name="🟤 Contenedor marrón — Orgánico",
        value="Restos de comida, cáscaras, posos de café, servilletas usadas y residuos biodegradables.",
        inline=False
    )

    embed.add_field(
        name="⚫ Contenedor gris — Resto",
        value="Pañales, cerámica, polvo, objetos pequeños no reciclables y residuos no clasificados.",
        inline=False
    )

    embed.add_field(
        name="☣️ Punto limpio — Residuos especiales",
        value="Pilas, baterías, aparatos electrónicos, pinturas, medicamentos y aceite usado.",
        inline=False
    )

    embed.set_footer(text="Las normas pueden variar según tu localidad.")

    await ctx.send(embed=embed)
@bot.command()
async def ideas(ctx):
    img_name = random.choice(os.listdir("ideas"))
    with open(f'ideas/{img_name}', 'rb') as f:
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

bot.run(token)