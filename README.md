# KittyBot

A Telegram bot that sends random cat photos on demand — with a dog API fallback.

---

## Features

- `/start` — greets the user by name, sends a cat photo, and adds a `/newcat` keyboard button
- `/newcat` — fetches and sends a new random cat photo
- **Fallback** — if The Cat API is unavailable, automatically falls back to The Dog API
- Responds to any plain text message with a greeting

---

## Tech Stack

| | |
|---|---|
| Language | Python 3 |
| Bot framework | pyTelegramBotAPI (`telebot`) |
| HTTP | `requests` |
| Config | `python-dotenv` |
| API | [thecatapi.com](https://thecatapi.com) / [thedogapi.com](https://thedogapi.com) |

---

## Setup

```bash
git clone https://github.com/Shipovmax/Kittybot
cd Kittybot

pip install pytelegrambotapi requests python-dotenv
```

Create a `.env` file:

```env
TOKEN=your_telegram_bot_token
```

Run:

```bash
python kittybot.py
```

---

## Commands

| Command | Description |
|---------|-------------|
| `/start` | Start the bot, get a cat photo + keyboard button |
| `/newcat` | Get a new random cat photo |

---

## Author

- GitHub: [Shipovmax](https://github.com/Shipovmax)
- Email: shipov.max@icloud.com
