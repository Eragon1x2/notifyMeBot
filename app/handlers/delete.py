from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from app.db.events import delete_event, get_events
from app.keyboards.menu import cancel_menu, main_menu
from app.utils.format_events import format_events

router = Router()


class DeleteEventState(StatesGroup):
    waiting_for_number = State()


@router.message(Command("delete"))
@router.message(F.text == "Delete Event")
async def delete_handler(message: types.Message, state: FSMContext) -> None:
    try:
        events = await get_events(telegram_user_id=message.from_user.id)
        if not events:
            await message.reply("You have no events to delete.")
            return

        event_ids = {
            str(index): event.id for index, event in enumerate(events, start=1)
        }
        await state.update_data(event_ids=event_ids)

        text = format_events(events)
        await message.reply(
            f"Choose an event to delete:\n\n{text}\n\n"
            "Please reply with the event number.",
            reply_markup=cancel_menu,
        )
        await state.set_state(DeleteEventState.waiting_for_number)
    except Exception as e:
        print(f"Error showing events: {e}")
        await message.reply(
            "An error occurred while fetching your events. Please try again later."
        )


@router.message(DeleteEventState.waiting_for_number)
async def process_number(message: types.Message, state: FSMContext) -> None:
    try:
        number = message.text.strip()
        data = await state.get_data()
        event_ids = data.get("event_ids", {})
        event_id = event_ids.get(number)

        if event_id is None:
            await message.reply("Invalid number. Please choose a number from the list.")
            return

        deleted_event = await delete_event(event_id=event_id)
        if deleted_event is None:
            await message.reply(
                "Event not found. It may have already been deleted.",
                reply_markup=main_menu,
            )
            await state.clear()
            return

        await message.reply(
            f"Event '{deleted_event.title}' deleted successfully!",
            reply_markup=main_menu,
        )
        await state.clear()
    except Exception as e:
        print(f"Error deleting event: {e}")
        await message.reply(
            "An error occurred while deleting the event. Please try again later."
        )
