# Telegram Assistant

Telegram Assistant is a modular Telegram bot for conversational help, web search, file and image analysis, context compression, and configurable history storage.

This is one of my first larger projects created with AI-agent assistance. I decided to share it as an early, work-in-progress project. It is not perfect and is still being tested, but it has grown substantially beyond the original scope.

The system prompts determine the assistant's role and personality, so the project is not limited to Linux Mint. It can be adapted to other topics and workflows.

## Quick start

### Requirements

- Linux
- Python 3.11 or newer
- A Telegram bot token from `@BotFather`
- Your Telegram user ID
- At least one supported LLM provider
- Optional: a local SearXNG instance

### Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Open `.env` and enter at least:

```env
TELEGRAM_BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
ADMIN_ID=YOUR_TELEGRAM_USER_ID
```

Example Gemini configuration:

```env
LLM_PROVIDER=gemini
CHAT_PROVIDER=gemini
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.1-flash-lite

CODE_PROVIDER=groq
GROQ_API_KEY=YOUR_GROQ_API_KEY
```

Empty API keys disable the corresponding provider.

Start the bot:

```bash
python bot.py
```

## Optional systemd service

```bash
sudo cp linuxmint_bot.service.example /etc/systemd/system/linuxmint_bot.service
sudo systemctl daemon-reload
sudo systemctl enable --now linuxmint_bot
sudo systemctl status linuxmint_bot
```

Update `WorkingDirectory` and `ExecStart` in the example service to match your installation directory.

## Commands and interactions

- `/start` — Start the bot or check authorization status
- `/help` — Show available commands
- `/settings` — Open provider and context settings
- `/context` — Display context usage
- `/compress` — Compress conversation history
- `/clear` — Clear private or group history
- `/web <question>` — Start a web search
- `/search <question>` — Alias for web search
- `/code <task>` — Request a code-focused response
- `/frage <question>` — Ask a normal chat question
- Write directly in a private chat
- Mention the bot or reply to one of its messages in a group

## Useful `.env` settings

- `TELEGRAM_BOT_TOKEN`, `ADMIN_ID`
- `LLM_PROVIDER`, `CHAT_PROVIDER`, `CODE_PROVIDER`, `SEARCH_PROVIDER`
- `GEMINI_API_KEY`, `GROQ_API_KEY`, `OPENROUTER_API_KEY`
- `MAX_PRIVATE_HISTORY`, `MAX_GROUP_HISTORY`
- `HISTORY_SPLIT_ENABLED`, `HISTORY_RAM_MODE`
- `HISTORY_FLUSH_INTERVAL_SECONDS`, `HISTORY_COMPACT_AFTER_MESSAGES`

## Project structure

```text
bot.py                         Main bot implementation
config.py                      Environment-based configuration
.env.example                  Configuration template
linuxmint_bot.service.example systemd service example
requirements.txt              Python dependencies
```

## License

Licensed under the GNU General Public License v3.0. See [LICENSE](LICENSE).
## Topics / Keywords

`telegram-bot`, `llm`, `ai-assistant`, `gemini`, `groq`, `openrouter`, `ollama`, `searxng`, `linux-mint`, `python`, `telegram`, `web-search`, `chatbot`, `context-compression`
