import os
import logging
import discord
from discord.ext import commands
from dotenv import load_dotenv
import asyncio

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
if not DISCORD_TOKEN:
    raise ValueError("Discord token não encontrado. Verifique o arquivo .env")

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("ThreadMind")

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

COGS = ["summarize"]

async def load_cogs():
    for cog in COGS:
        try:
            await bot.load_extension(f"cogs.{cog}")
            logger.info(f"Cog carregado: {cog}")
        except Exception as e:
            logger.error(f"Erro ao carregar cog {cog}: {e}")


@bot.event
async def on_ready():
    logger.info(f"Bot conectado como {bot.user.name}")
    logger.info(f"Servidores conectados: {len(bot.guilds)}")
    logger.info("ThreadMind está ativo e pronto!")
    await bot.change_presence(
        activity=discord.Game(name="/resumir para gerar resumos")
    )
    await bot.tree.sync()

async def main():
    async with bot:
        await load_cogs()
        await bot.start(DISCORD_TOKEN)


if __name__ == "__main__":
    asyncio.run(main())
