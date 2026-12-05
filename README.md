<p align="center">
  <img src="assets/scalesmod.png" alt="ScalesMod PFP" width="200" height="200">
</p>

<h1 align="center">ScalesMod</h1>

<p align="center">
  A modular Discord bot for server moderation, automated protection, and customizable Cogs.<br>
  Built with <code>discord.py</code> and managed with <code>uv</code>.
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&amp;logo=python&amp;logoColor=white" alt="Python 3.10 or newer"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-3176A6?style=for-the-badge" alt="MIT license"></a>
  <a href="https://docs.astral.sh/uv/"><img src="https://img.shields.io/badge/uv-DE5FE9?style=for-the-badge&amp;logo=uv&amp;logoColor=white" alt="Managed with uv"></a>
</p>

<p align="center">
  <a href="https://github.com/unclemelo/ScalesMod/actions/workflows/lint.yml"><img src="https://img.shields.io/badge/Lint-Ruff-D7FF64?style=for-the-badge&amp;logo=ruff&amp;logoColor=white" alt="Lint and format with Ruff"></a>
</p>

<p align="center">
  <a href="#installation">Installation</a> &middot;
  <a href="#configuration">Configuration</a> &middot;
  <a href="#creating-a-cog">Cogs</a> &middot;
  <a href="#permissions">Permissions</a> &middot;
  <a href="#roadmap">Roadmap</a>
</p>

---

## Features

- **Modular Architecture** – Features are separated into individual Cogs.
- **Automatic Cog Loading** – Loads extensions from the `cogs/` directory on startup.
- **Error Handling** – Reports startup, extension-loading, and Discord connection issues.
- **GIF Upload Protection** – Blocks uploaded `.gif` attachments while allowing Discord's built-in GIF picker.
- **Console Logging** – Color-coded startup, status, and error output.
- **Environment Configuration** – Keeps sensitive tokens and settings outside source files.

---

## Installation

Python 3.10 or newer and [uv](https://docs.astral.sh/uv/getting-started/installation/) are required, along with a Discord Bot Application and token.

Clone the repository and install dependencies:

```bash
git clone https://github.com/unclemelo/ScalesMod
cd ScalesMod
uv sync
```

If you are setting up dependencies manually:

```bash
uv add discord.py python-dotenv colorama
uv add --dev ruff
```

---

## Configuration

Create a `.env` file in the project root:

```env
TOKEN=YOUR_DISCORD_BOT_TOKEN
```

> [!IMPORTANT]
> Never commit `.env` or your Discord bot token to GitHub.

Make sure your `.gitignore` excludes local environment files and build/cache artifacts:

```gitignore
.env
.venv/
__pycache__/
*.pyc
.ruff_cache/
```

---

## Running ScalesMod

Start the bot from the project root:

```bash
uv run python main.py
```

On startup and shutdown, the console reports:

- Bot startup and Discord connection status
- Successfully loaded Cogs and any failed extensions
- Clean shutdown status

---

## Creating a Cog

ScalesMod uses the `discord.py` Cog system and automatically discovers Python files in `cogs/` when starting.

1. Create a Python file inside `cogs/`.
2. Define a `commands.Cog` subclass.
3. Register event listeners or commands.
4. Add an asynchronous `setup(bot)` function.

```python
import discord
from discord.ext import commands


class ExampleCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print("ExampleCog is ready!")


async def setup(bot):
    await bot.add_cog(ExampleCog(bot))
```

Save the file as `cogs/example.py`.

> [!NOTE]
> New Cogs are picked up on the next bot startup unless you add extension-reloading commands.

---

## Permissions

Enable **Message Content Intent** for the bot in the Discord Developer Portal, and grant these permissions in your server:

| Permission | Purpose |
| --- | --- |
| View Channels | Read server channels |
| Send Messages | Send moderation notices |
| Read Message History | Access message history for checks and actions |
| Manage Messages | Delete prohibited attachments |

---

## Development & Quality Checks

ScalesMod uses [Ruff](https://docs.astral.sh/ruff/) for linting and formatting:

```bash
uv run ruff check .
uv run ruff check . --fix
uv run ruff format .
uv run ruff format --check .
```

Run both checks together before opening a pull request:

```bash
uv run ruff check . && uv run ruff format --check .
```

---

## Roadmap

- [x] Modular Cog architecture
- [x] Automatic Cog loading
- [x] Console logging
- [x] GIF upload protection
- [ ] Automated testing
- [ ] GitHub Actions CI
- [ ] Moderation logging
- [ ] Warning system
- [ ] Configurable moderation settings
- [ ] Cog reload commands
- [ ] Database integration

---

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

1. Keep new features modular and aligned with the existing Cog layout.
2. Run Ruff lint and format checks before submitting.
3. Test your changes before opening a pull request.

---

## License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  <strong>ScalesMod</strong> &mdash; Modular moderation for Discord.
</p>