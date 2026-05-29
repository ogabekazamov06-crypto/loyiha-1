import telebot
from telebot import types
from deep_translator import GoogleTranslator, single_detection
from gtts import gTTS
import os

def text_to_audio(text, lang):
    filename = "voice.mp3"

    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
    return filename

TOKEN = "8088619300:AAFagn791h8f1Sx6pDMmbf24CTn3kZE3S6U"
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Salom! Tarjima qilmoqchi bo‘lgan matnni yuboring:",
    )


@bot.message_handler(func=lambda message: True)
def choose_language(message):
    user_text = message.text


    markup = types.InlineKeyboardMarkup()
    btn_uz = types.InlineKeyboardButton("O'zbekcha 🇺🇿", callback_data=f"to_uz|{user_text}")
    btn_ru = types.InlineKeyboardButton("Ruscha 🇷🇺", callback_data=f"to_ru|{user_text}")
    btn_en = types.InlineKeyboardButton("Inglizcha 🇬🇧", callback_data=f"to_en|{user_text}")
    markup.add(btn_uz, btn_ru, btn_en)

    bot.send_message(
        message.chat.id,
        f"Matningiz: {user_text}\nQaysi tilga tarjima qilamiz?",
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    data = call.data.split("|")
    lang = data[0]
    text = data[1]

    try:

        detected_lang = single_detection(text, api_key="951c08337cfd7b1a0bbc331e3cb369ca")

        if lang == "to_uz":
            if detected_lang == "uz":
                bot.send_message(call.message.chat.id, "⚠️ Bu matn allaqachon o'zbek tilida!")
                return
            translated = GoogleTranslator(source='auto', target='uz').translate(text)
            bot.send_message(call.message.chat.id, f"O'zbekcha: {translated}")

        elif lang == "to_ru":
            if detected_lang == "ru":
                bot.send_message(call.message.chat.id, "⚠️ Bu matn allaqachon rus tilida!")
                return
            translated = GoogleTranslator(source='auto', target='ru').translate(text)
            bot.send_message(call.message.chat.id, f"Ruscha: {translated}")

        elif lang == "to_en":
            if detected_lang == "en":
                bot.send_message(call.message.chat.id, "⚠️ Bu matn allaqachon ingliz tilida!")
                return
            translated = GoogleTranslator(source='auto', target='en').translate(text)


            audio_file = text_to_audio(translated, 'en')
            bot.send_message(call.message.chat.id, f"Inglizcha: {translated}")


            with open(audio_file, 'rb') as audio:
                bot.send_voice(call.message.chat.id, audio)
            os.remove(audio_file)

    except Exception as e:
        bot.send_message(call.message.chat.id, f"Xatolik: {e}")


if __name__ == '__main__':
    bot.infinity_polling()