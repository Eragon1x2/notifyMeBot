from datetime import datetime, timedelta

from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from app.db.events import add_event
from app.keyboards.menu import cancel_menu, main_menu

router = Router()


class AddEventState(StatesGroup):
    waiting_for_title = State()
    waiting_for_time = State()


@router.message(Command("add"))
@router.message(F.text == "Add Event")
async def start_add_event(message: types.Message, state: FSMContext) -> None:
    await message.reply("Please enter the event title:", reply_markup=cancel_menu)
    await state.set_state(AddEventState.waiting_for_title)


@router.message(AddEventState.waiting_for_title)
async def process_title(message: types.Message, state: FSMContext) -> None:
    await state.update_data(title=message.text)
    await message.reply(
        "Please enter the event time (YYYY-MM-DD HH:MM):",
        reply_markup=cancel_menu,
    )
    await state.set_state(AddEventState.waiting_for_time)


@router.message(AddEventState.waiting_for_time)
async def process_time(message: types.Message, state: FSMContext) -> None:
    data = await state.get_data()
    title = data.get("title")

    try:
        event_time = datetime.strptime(message.text, "%Y-%m-%d %H:%M")
        remind_at = event_time - timedelta(minutes=30)
        await add_event(
            telegram_user_id=message.from_user.id,
            chat_id=message.chat.id,
            title=title,
            event_time=event_time,
            remind_at=remind_at,
        )
        await message.reply(
            f"Event '{title}' added successfully!",
            reply_markup=main_menu,
        )
    except ValueError:
        await message.reply(
            "Invalid date format. Please use YYYY-MM-DD HH:MM.",
            reply_markup=cancel_menu,
        )
        return

    await state.clear()


# @router.message(Command("add_event"))
# async def add_event_handler(message: types.Message) -> None:
#     try :
#         await message.reply("")
#         add_event(
#             telegram_user_id=message.from_user.id,
#             chat_id=message.chat.id,
#             title="Sample Event",
#             event_time=datetime.now(),
#             remind_at=datetime.now()
#         )
#     except Exception as e:
#         print(f"Error adding event: {e}")
