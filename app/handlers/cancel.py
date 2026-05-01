from aiogram import F, Router, types
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext

from app.keyboards.menu import main_menu

router = Router()


@router.message(StateFilter("*"), F.text == "Cancel")
async def cancel_handler(message: types.Message, state: FSMContext) -> None:
    current_state = await state.get_state()

    if current_state is None:
        await message.reply("Nothing to cancel.", reply_markup=main_menu)
        return

    await state.clear()
    await message.reply("Action cancelled.", reply_markup=main_menu)
