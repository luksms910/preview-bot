
import discord
import os, random
import requests
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 15):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir('images'))
    with open(f'images/{img_name}', 'rb') as f:
            picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)
    
@bot.command('duck')
async def duck(ctx):
    '''Uma vez que chamamos o comando duck, o programa chama a função get_duck_image_url '''
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def lixeira(ctx):
     await ctx.send('Separe corretamente seus resíduos: \n 🟦 Papel → lixeira azul \n 🟥 Plástico → lixeira vermelha \n 🟩 Vidro → lixeira verde \n 🟨 Metal → lixeira amarela \n 🟫 Orgânicos → lixeira marrom \n ⬛ Rejeitos → lixeira cinza')

@bot.command()
async def decomposição(ctx):
     await ctx.send('Tempo de decomposição na natureza: \n 📄 Papel: de 3 a 6 meses \n 🥤 Plástico: cerca de 450 anos \n 🍾 Vidro: mais de 4.000 anos (ou tempo indeterminado) \n 🥫 Metal: de 100 a 500 anos \n 🍎 Resíduos orgânicos: de 2 semanas a 6 meses')

@bot.command()
async def reduzir(ctx):
     await ctx.send('Como reduzir o descarte de lixo: \n ♻️ Pratique os 3 Rs: Reduzir, Reutilizar e Reciclar \n 🛍️ Use sacolas, garrafas e copos reutilizáveis. \n 🍎 Evite o desperdício de alimentos e, quando possível, faça compostagem dos resíduos orgânicos. \n 📦 Prefira produtos com menos embalagens ou embalagens recicláveis. \n 🚮 Separe os resíduos corretamente e descarte-os nas lixeiras adequadas.')

@bot.command()
async def eletrônico(ctx):
     await ctx.send('Onde descartar lixo eletrônico: \n 💻 Celulares, computadores, pilhas, baterias, cabos e outros eletrônicos não devem ser jogados no lixo comum. Leve-os a ecopontos, pontos de coleta de lixo eletrônico ou lojas e fabricantes que recebem esses materiais para reciclagem, garantindo um descarte seguro e reduzindo os impactos ao meio ambiente.')

@bot.command()
async def reutilizar(ctx):
    await ctx.send('Como reutilizar o lixo: \n ♻️ Antes de descartar, pense em uma nova utilidade para os materiais. Potes de vidro podem virar porta-temperos, garrafas PET podem ser usadas como vasos, caixas de papelão servem para organização e folhas de papel podem ser reaproveitadas para rascunhos. Reutilizar reduz a produção de lixo e ajuda a preservar o meio ambiente.')

@bot.command()
async def consequências(ctx):
    await ctx.send('Consequências do descarte inadequado de lixo: \n 🚯 Jogar lixo em locais impróprios pode poluir o solo, a água e o ar, causar enchentes pelo entupimento de bueiros, atrair animais transmissores de doenças, prejudicar a fauna e a flora e aumentar os riscos à saúde da população. Descartar corretamente os resíduos ajuda a proteger o meio ambiente e a qualidade de vida.')

@bot.command()
async def comandos(ctx):
    await ctx.send('para saber sobre como reclicar ou oque fazer com o seu lixo use esses comandos: \n $lixeira: para saber em qual lixeira colocar seu lixo \n $decomposição: para saber o tempo de decomposição dos resíduos \n $reduzir: para saber como reduzir seu consumo de lixo \n $eletrônico: onde colocar seu lixo eletrônico \n $reutilizar: como reutilizar seu lixo \n $consequências: para saber as concequências do descarte indevido do lixo')

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Imagem salva em ./{attachment.filename}")
            await ctx.send(get_class('./keras_model.h5','./labels.txt', f'{attachment.filename}'))
    else:
        await ctx.send("Você esqueceu de enviar a imagem :(")



bot.run("")

'''@bot.command()
async def (ctx):
    await ctx.send('')'''