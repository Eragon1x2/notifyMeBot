from aiogram import F, Router, types
from aiogram.filters import Command

from app.db.events import get_events
from app.utils.format_events import format_events

router = Router()


@router.message(Command("show"))
@router.message(F.text == "Show Events")
async def show_events_handler(message: types.Message) -> None:
    try:
        events = await get_events(telegram_user_id=message.from_user.id)
        if not events:
            await message.reply("You have no active events.")
            return

        text = format_events(events)
        await message.reply(f"Active events:\n\n{text}")
    except Exception as e:
        print(f"Error showing events: {e}")
