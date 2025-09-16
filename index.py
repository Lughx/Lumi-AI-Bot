import discord
from discord.ext import commands
import os
import asyncio
import creds
from flask import Flask, jsonify, request
import threading
import pytz
import datetime
from chat import *

intents = discord.Intents.default()
intents.message_content = True

client = commands.Bot(command_prefix="t!", intents=intents)

@client.event
async def on_ready():
    #await client.change_presence(status=discord.Status.online, activity=discord.Game(name="Lughx"))
    print(f"i'm ready {client.user}")
    while True:
        nameFile = "message.txt"
        if datetime.datetime.now(pytz.timezone("America/Mexico_City")).hour == 15 and not os.path.exists(nameFile):
            file = open(nameFile, "a")
            data = [{"role": "user", "content": "Crea solo el texto de un aviso para recordarle a una persona llamada ukurito que tiene que hacer el mod de un juego"}]
            res = gpt3_completion(data, tokens=100)
            channel = await client.fetch_channel(859632832023363607)
            await channel.send(f"{res}\n\n<@!399714444999131147>")
            file.close()
        elif datetime.datetime.now(pytz.timezone("America/Mexico_City")).hour != 15 and os.path.exists(nameFile):
            os.remove(nameFile)

        await asyncio.sleep(10)

async def load():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await client.load_extension(f"cogs.{filename[:-3]}")

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "message": "uwu"
    })

@client.command()
async def sincronizar(ctx):
    await client.tree.sync()
    await ctx.send("Listo")

async def main():
    await load()
    """ thread1 = threading.Thread(target= lambda: app.run(port=8080, host="0.0.0.0"))
    print("loading server")
    thread1.start()
    print("loading discord") """
    await client.start(creds.DISCORD_TOKEN)
    
asyncio.run(main())