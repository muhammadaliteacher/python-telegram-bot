from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

telefon_kb = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text="📞 Telefon raqamni yuborish", request_contact=True)]],
    resize_keyboard=True,
    one_time_keyboard=True,
)


def users_kb(users):
    buttons = []
    for user in users:
        text = f"{user['name']} | {user['phone']}"
        buttons.append([InlineKeyboardButton(text=text, callback_data=f"user_{user['_id']}")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)
