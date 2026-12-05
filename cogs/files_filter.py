import discord
from discord.ext import commands

# Files to block
files = [".exe", ".bat", ".scr", ".vbs", ".cmd", ".ps1", ".msi", ".zip", ".rar", ".7z", ".env"]

class FilesFilter(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):

        if message.author.bot:
            return
        
        # Check for uploaded files
        for attachment in message.attachments:
            if attachment.filename.lower().endswith(tuple(files)):
                try:
                    await message.delete()

                    await message.channel.send(
                        f"{message.author.mention}, uploading files that aren't allowed is against the server rules.",
                        delete_after=8,
                    )

                except discord.Forbidden:
                    pass
                
                except discord.HTTPException as e:
                    print(f"[File Filter] Failed to delete message: {e}")

                return

async def setup(bot: commands.Bot):
    await bot.add_cog(FilesFilter(bot))