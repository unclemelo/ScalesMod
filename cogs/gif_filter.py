
import discord
from discord.ext import commands


class GifFilter(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):

        if message.author.bot:
            return

        # Check uploaded attachments
        for attachment in message.attachments:
            if attachment.filename.lower().endswith(".gif"):

                try:
                    await message.delete()

                    await message.channel.send(
                        f"{message.author.mention}, uploading GIF files "
                        "is not allowed. Please use Discord's GIF picker instead.",
                        delete_after=8
                    )

                except discord.Forbidden:
                    pass

                except discord.HTTPException as e:
                    print(f"[GIF FILTER] Failed to delete message: {e}")

                return


async def setup(bot: commands.Bot):
    await bot.add_cog(GifFilter(bot))
