# Telegram Reminder Bot

An asynchronous Telegram bot for creating events, storing them in SQLite, and
sending reminders in the background.

## Features

- Add events through a step-by-step chat flow.
- Store events with SQLAlchemy and SQLite.
- Show active events.
- Show reminder history.
- Delete active events by choosing a number from the list.
- Send automatic reminders in the background.
- Use reply keyboard buttons for common actions.
- Load secrets from environment variables.

## Tech Stack

- Python 3.9+
- aiogram
- SQLAlchemy
- SQLite
- uv
- ruff

## Project Structure

```text
app/
  db/          Database setup, models, and event queries
  handlers/    Telegram command and message handlers
  keyboards/   Reply keyboard markup
  services/    Background reminder checker
  utils/       Small formatting helpers
  main.py      Application entry point
```

## Commands

- `/start` - show the main menu.
- `/add` - add a new event.
- `/show` - show active events.
- `/delete` - delete an active event.
- `/history` - show completed reminders.

The bot also provides reply keyboard buttons for the main actions:

- Add Event
- Show Events
- Delete Event
- History
- Cancel

## Example Flow

```text
User: /add
Bot: Please enter the event title:
User: Team call
Bot: Please enter the event time (YYYY-MM-DD HH:MM):
User: 2026-05-01 18:30
Bot: Event 'Team call' added successfully!
```

Active events are displayed in a readable numbered format:

```text
Active events:

1. Team call
   Event time: May 01, 2026 at 18:30
   Reminder: May 01, 2026 at 18:00
```

## Environment Variables

Create a `.env` file in the project root:

```env
BOT_TOKEN=your_telegram_bot_token_here
```

Do not commit `.env` to Git.

An `.env.example` file can be used to document required variables without
exposing real credentials.

## Installation

```bash
uv sync --dev
```

## Run

```bash
uv run python -m app.main
```

## Code Style

Format and fix simple issues:

```bash
uv run ruff format app
uv run ruff check --fix app
```
