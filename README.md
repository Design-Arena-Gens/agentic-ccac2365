# Python Discord Bot

Self-contained Discord bot built with `discord.py` and designed for quick deployment to any Python environment.

## Getting Started

### Requirements

- Python 3.10+
- Discord bot token with the necessary privileged intents enabled in the [Discord Developer Portal](https://discord.com/developers/applications)

### Setup

1. Duplicate `.env.example` to `.env` and fill in your bot token and optional configuration values.
2. Install dependencies:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Enable the **Message Content Intent** and **Server Members Intent** for your bot in the Discord Developer Portal.

4. Run the bot:

   ```bash
   python -m bot.main
   ```

5. Invite the bot to your server using the OAuth2 URL built with the `bot` scope and desired permissions (recommended: `268823638`).

## Environment Variables

| Variable | Description |
| --- | --- |
| `DISCORD_BOT_TOKEN` | **Required.** Your bot's token. |
| `DISCORD_BOT_PREFIX` | Command prefix for legacy commands (default: `!`). |
| `DISCORD_BOT_ACTIVITY` | Custom status text displayed as "Playing". |
| `DISCORD_BOT_STATUS` | Presence status (`online`, `idle`, `dnd`, `invisible`). |
| `DISCORD_BOT_GUILD_IDS` | Optional comma-separated guild IDs for where to register slash commands instantly. |
| `DISCORD_TEST_GUILD_ID` | Optional guild ID used for staging/testing slash commands. |
| `DISCORD_BOT_LOG_LEVEL` | Python logging level (default: `INFO`). |

## Features

- Hybrid commands (prefix + slash) for `ping`, moderation, and fun utilities
- Automatic slash-command syncing per guild
- Welcome message when members join
- Slow mode and purge moderation helpers
- `.env` configuration with structured validation
- Structured logging output configured via environment variable

## Project Layout

```
bot/
├── __init__.py
├── cogs/
│   ├── core.py
│   ├── fun.py
│   └── moderation.py
├── config.py
├── logging_config.py
└── main.py
```

## Deployment Notes

- The bot is designed for long-lived processes (VM, container, background worker).
- Ensure the process restarts automatically after crashes (systemd, Docker, PM2, etc.).
- Keep your token secret; rotate it immediately if exposed.

## Development Tips

- Use a test guild (`DISCORD_TEST_GUILD_ID`) for rapid slash-command iteration.
- Wrap custom functionality in new cogs to keep logic isolated.
- Run `python -m compileall bot` before deployment to catch syntax errors.

## License

MIT
