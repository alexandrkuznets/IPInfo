from aiogram import types


def start_keyboard():
    kb = []
    ip = types.KeyboardButton(text="IP")
    my_ip = types.KeyboardButton(text="Мой IP")
    kb.extend([ip, my_ip])
    keyboard = types.ReplyKeyboardMarkup(keyboard=[kb], resize_keyboard=True)
    return keyboard