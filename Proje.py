import discord
from discord.ext import commands
import os
import random 
import requests
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)
@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')
@bot.command()
async def mem(ctx):
    files = os.listdir("images")
    f =  random.choice(files)
    with open(f"images/{f}", 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']


@bot.command('duck')
async def duck(ctx):
    '''duck komutunu çağırdığımızda, program ordek_resmi_urlsi_al fonksiyonunu çağırır.'''
    image_url = get_duck_image_url()
    await ctx.send(image_url)
@bot.command('recycle')
async def recycle(ctx,item:str):
    if item == "cam":
        await ctx.send("Cam atık kutusuna atarak geri dönüştürebilirsiniz.")
    elif item == "metal":
        await ctx.send("Metal atık kutusuna atarak geri dönüştürebilirsiniz.")
    elif item == "plastik":
         await ctx.send("Plastik atık kutusuna atarak geri dönüştürebilirsiniz.")
    else:
         await ctx.send("Maalesef böyle bir bilgiye sahip değiliz. Lütfen daha fazla bilgi için Türkiye Çevre Koruma Vakfı web sitesini ziyaret edin.")
         

bot.run("token")
