import discord
from discord.ext import commands
from logic import DB_Manager
from config import DATABASE, TOKEN  # Hem veritabanı adını hem tokenı alıyoruz

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)
db = DB_Manager(DATABASE)

@bot.event
async def on_ready():
    print(f'{bot.user.name} çalışıyor!')

@bot.command()
async def tarif(ctx, *, yemek_adi: str):
    # Veritabanında arama yapıyoruz
    sql = "SELECT * FROM tarifler WHERE yemek_adi LIKE ?"
    sonuc = db._DB_Manager__select_data(sql, (f'%{yemek_adi}%',))

    if sonuc:
        yemek = sonuc[0] # İlk eşleşen tarif
        
        await ctx.send(yemek)
    else:
        await ctx.send("Tarif bulunamadı!")


bot.run(TOKEN)
