from aiogram import F, Router, types
from aiogram.filters import Command

from app.db.events import get_events_history
from app.utils.format_events import format_events

router = Router()


@router.message(Command("history"))
@router.message(F.text == "History")
async def history_handler(message: types.Message) -> None:
    try:
        events = await get_events_history(telegram_user_id=message.from_user.id)

        if not events:
            await message.reply("You have no events in your history.")
            return

        text = format_events(events, show_reminder=False)

        await message.reply(f"Event history:\n\n{text}")
    except Exception as e:
        print(f"Error showing history: {e}")
