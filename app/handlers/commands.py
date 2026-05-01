from aiogram import Router, types
from aiogram.filters import CommandStart

from app.keyboards.menu import main_menu


router = Router()


@router.message(CommandStart())
async def command_start_handler(message: types.Message) -> None:
    await message.reply(
        "Hello! I'm your reminder bot. I will help you keep track of your "
        "events and send you reminders. Use /add to add a new event and /show "
        "to see your upcoming events.",
        reply_markup=main_menu,
    )
