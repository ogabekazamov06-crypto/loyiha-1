from telebot import types


def get_language_keyboard():

    markup = types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)

    btn_uz = types.KeyboardButton("O'zbekcha 🇺🇿")
    btn_ru = types.KeyboardButton("Ruscha 🇷🇺")
    btn_en = types.KeyboardButton("Inglizcha 🇬🇧")

    markup.add(btn_uz, btn_ru, btn_en)

    return markup