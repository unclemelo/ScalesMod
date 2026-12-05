import asyncio
import os
import traceback

import discord
from colorama import Fore, Style, init
from discord.ext import commands
from dotenv import load_dotenv

from utils.console import configure_console_encoding

# ──────────────────────────────────────────────
# Initialization

configure_console_encoding()
init(autoreset=True)
load_dotenv()

TOKEN = os.getenv("TOKEN")
COGS_DIR = "cogs"


# ──────────────────────────────────────────────
# Logging


def log(message: str, level: str = "info"):
    levels = {
        "info": Fore.CYAN + "[INFO]",
        "success": Fore.GREEN + "[SUCCESS]",
        "warn": Fore.YELLOW + "[WARN]",
        "error": Fore.RED + "[ERROR]",
        "critical": Fore.MAGENTA + "[CRITICAL]",
    }

    tag = levels.get(level, Fore.WHITE + "[LOG]")
    print(f"{tag} {Fore.WHITE}{message}{Style.RESET_ALL}")


# ──────────────────────────────────────────────
# Bot Setup

intents = discord.Intents.all()

client = commands.AutoShardedBot(command_prefix="!", shard_count=1, intents=intents)

client.remove_command("help")


# ──────────────────────────────────────────────
# Cog Loader


async def load_cogs():
    if not os.path.isdir(COGS_DIR):
        log(f"Cog directory '{COGS_DIR}' does not exist.", "critical")
        return

    loaded = 0
    failed = 0

    log("Loading cogs...", "info")

    for filename in sorted(os.listdir(COGS_DIR)):
        if not filename.endswith(".py") or filename.startswith("_"):
            continue

        extension = f"{COGS_DIR}.{filename[:-3]}"

        try:
            await client.load_extension(extension)
            log(f"Loaded {extension}", "success")
            loaded += 1

        except (
            ImportError,
            ModuleNotFoundError,
            AttributeError,
            TypeError,
            commands.ExtensionError,
        ) as e:
            log(f"Failed to load {extension}: {e}", "error")
            traceback.print_exc()
            failed += 1

    log(
        f"Cog loading complete: {loaded} loaded, {failed} failed.",
        "success" if failed == 0 else "warn",
    )


# ──────────────────────────────────────────────
# Discord Events


@client.event
async def on_ready():
    if client.user:
        log(f"Connected as {client.user} ({client.user.id})", "success")


# ──────────────────────────────────────────────
# Main


async def main():
    if not TOKEN:
        log("TOKEN is missing from your .env file.", "critical")
        return

    log("Starting ScalesMod...", "info")

    try:
        await load_cogs()

        await client.start(TOKEN)

    except discord.LoginFailure:
        log("Invalid Discord bot token.", "critical")

    except discord.PrivilegedIntentsRequired:
        log("Missing privileged intents in Discord Developer Portal.", "critical")

    except discord.HTTPException as e:
        log(f"Discord HTTP error: {e}", "error")

    except KeyboardInterrupt:
        log("Shutdown requested.", "warn")

    except (discord.DiscordException, OSError, RuntimeError, ValueError) as e:
        log(f"Unexpected startup error: {e}", "critical")
        traceback.print_exc()

    finally:
        if not client.is_closed():
            await client.close()

        log("ScalesMod has shut down.", "info")


if __name__ == "__main__":
    asyncio.run(main())
