from discord.ext import commands
import discord
from discord import app_commands
import datetime
from utils.ai_client import summarize_text

class Summarize(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="resumir", description="Gera um resumo do canal")
    async def resumir(self, interaction: discord.Interaction, horas: int = 24):
        await interaction.response.defer()
        now = datetime.datetime.utcnow()
        since = now - datetime.timedelta(hours=horas)
        messages = []
        async for msg in interaction.channel.history(after=since, limit=200):
            messages.append(f"{msg.author.display_name}: {msg.content}")
        full_text = "\n".join(messages)
        resumo = summarize_text(full_text)
        await interaction.followup.send(f"🧠 **Resumo das últimas {horas}h:**\n{resumo}")


async def setup(bot: commands.Bot):
    await bot.add_cog(Summarize(bot))
