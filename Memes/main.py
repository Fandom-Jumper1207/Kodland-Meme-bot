import random
import os
import requests

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)
images = [
    image_name
    for image_name in os.listdir('Images')
    if image_name.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp'))
]
@bot.event
async def on_ready():
    print(f'Ha iniciado sesión como {bot.user}')

@bot.command()
async def mem(ctx):
    img_name = random.choice(images)
    with open(f'Images/{img_name}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command()
async def dog(ctx):
    '''Una vez que llamamos al comando dog, 
    el programa llama a la función get_dog_image_url'''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

bot.run("MTU0MDE3NDQ5MTc5NDAxNDI3OQ.G8W7UF.D0AiBm7pjYKzsuL-EKy1A1_Q_4n-YOaOsPGXwU")