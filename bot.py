import telebot
from telebot import types
import os
from dotenv import load_dotenv





TOKEN = "BOT_TOKEN"

load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

def categories_menu():

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    categories = os.listdir("media")

    for category in categories:

        if os.path.isdir(f"media/{category}"):

            markup.add(types.KeyboardButton(category))

    markup.add(types.KeyboardButton("informasiya"))

    return markup




def send_album(chat_id, folder):

    try:

        media = []

        text_path = f"{folder}/text.txt"
        caption = ""

        if os.path.exists(text_path):
            with open(text_path, "r", encoding="utf-8") as f:
                caption = f.read()

        files = sorted(os.listdir(folder))

        photos = [f for f in files if f.endswith(".png") or f.endswith(".jpg")]

        for i, file in enumerate(photos):

            path = f"{folder}/{file}"

            with open(path, "rb") as photo:

                if i == len(photos) - 1:
                    media.append(types.InputMediaPhoto(photo.read(), caption=caption))
                else:
                    media.append(types.InputMediaPhoto(photo.read()))

        if media:
            bot.send_media_group(chat_id, media)

    except Exception as e:
        print("ALBUM ERROR:", e)




def send_category(chat_id, category):

    path = f"media/{category}"

    models = sorted(os.listdir(path))

    for model in models:

        folder = f"{path}/{model}"

        if os.path.isdir(folder):

            send_album(chat_id, folder)




@bot.message_handler(commands=["start"])
def start(message):

    bot.send_message(
        message.chat.id,
        "Mahsulotni tanlang",
        reply_markup=categories_menu()
    )




@bot.message_handler(content_types=["text"])
def bot_menu(message):

    text = message.text.lower()

    try:

        if text == "informasiya":

            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton("bizning manzil"),
                types.KeyboardButton("zakaz uchun telefon"),
                types.KeyboardButton("orkaga")
            )

            bot.send_message(message.chat.id, "Kerakli bo‘limni tanlang", reply_markup=markup)

        elif text == "bizning manzil":

            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton("zakaz uchun telefon"),
                types.KeyboardButton("orkaga")
            )

            bot.send_message(message.chat.id, " 23 Fevral", reply_markup=markup)

        elif text == "zakaz uchun telefon":

            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(types.KeyboardButton("orkaga"))

            bot.send_message(message.chat.id, "+998933468632", reply_markup=markup)

        elif text == "orkaga":

            bot.send_message(
                message.chat.id,
                "Mahsulotlar",
                reply_markup=categories_menu()
            )

        elif text in os.listdir("media"):

            send_category(message.chat.id, text)

        else:

            bot.send_message(message.chat.id, "Tugmani tanlang.")

    except Exception as e:

        print("❌ ОШИБКА:", e)

        bot.send_message(
            message.chat.id,
            "⚠️ Xatolik yuz berdi.\nIltimos qayta urinib ko‘ring."
        )




bot.infinity_polling(timeout=10, long_polling_timeout=5)

