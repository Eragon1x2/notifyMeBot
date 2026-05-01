from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Add Event")],
        [KeyboardButton(text="Delete Event")],
        [
            KeyboardButton(text="Show Events"),
            KeyboardButton(text="History"),
        ],
    ],
    resize_keyboard=True,
)

cancel_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Cancel")],
    ],
    resize_keyboard=True,
)
