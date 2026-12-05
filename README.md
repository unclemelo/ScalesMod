# ScalesMod

**A modular Discord moderation bot built with Python and discord.py.**

ScalesMod is designed to provide server moderation, automated protection, and customizable functionality through a modular Cog system.

---

## Features

- **Modular Architecture** – Features are separated into individual Cogs.
- **Automatic Cog Loading** – Loads extensions from the `cogs/` directory.
- **Error Handling** – Reports startup, extension-loading, and Discord connection errors.
- **GIF Upload Protection** – Blocks uploaded `.gif` attachments while allowing Discord's built-in GIF picker.
- **Console Logging** – Color-coded startup and error messages.
- **Environment Configuration** – Keeps sensitive configuration outside the source code.

---

## Requirements

- Python 3.10+
- [uv](https://docs.astral.sh/uv/)
- A Discord Bot Application
- Discord Bot Token

---

## Installation

Clone the repository:

```bash
git clone https://github.com/unclemelo/ScalesMod
cd ScalesMod
```

Install dependencies:

```bash
uv sync
```

If you're setting up dependencies manually:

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

**Important:** Never commit your bot token to GitHub.

Add the following to `.gitignore`:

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

The console will report:
- Bot startup status.
- Successfully loaded Cogs.
- Failed Cog extensions.
- Discord connection status.
- Shutdown status.

---

## Creating a Cog

ScalesMod uses the `discord.py` Cog system.

To add a new feature:

1. Create a Python file inside `cogs/`.
2. Define a Cog class.
3. Register event listeners or commands.
4. Add an asynchronous `setup()` function.

Example:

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

Save it as:

```text
cogs/example.py
```

ScalesMod automatically discovers and loads Python files inside `cogs/` when starting.

**Note:** New Cogs are loaded on the next bot startup unless you implement extension reloading.

---

## Development & Quality Checks

ScalesMod uses Ruff for linting and formatting.

### Run lint checks

```bash
uv run ruff check .
```

### Automatically fix lint issues

```bash
uv run ruff check . --fix
```

### Format the project

```bash
uv run ruff format .
```

### Check formatting without changing files

```bash
uv run ruff format --check .
```

### Run all checks

```bash
uv run ruff check . && uv run ruff format --check .
```

---

## GitHub Status Checks

You can use the following badges in your repository once GitHub Actions is configured:

```markdown
![Lint](https://github.com/unclemelo/ScalesMod/actions/workflows/lint.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
```

The lint badge requires a GitHub Actions workflow. The Python and license badges are informational.

---

## Discord Bot Permissions

Recommended permissions:

| Permission | Purpose |
|---|---|
| View Channels | Read server channels |
| Send Messages | Send moderation notices |
| Read Message History | Access message history |
| Manage Messages | Delete prohibited attachments |

Enable **Message Content Intent** in the Discord Developer Portal.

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

When submitting changes:

1. Keep features modular.
2. Follow the existing Cog structure.
3. Run Ruff before submitting.
4. Test new functionality before opening a pull request.

---

## License

MIT LICENSE

---

**ScalesMod** — Modular moderation for Discord.