import os
import time
import telebot
from telebot import types

TOKEN = os.getenv('BOT_TOKEN')

if not TOKEN:
    print("BOT_TOKEN не найден")
    exit()

bot = telebot.TeleBot(TOKEN)
SPAM_DELAY = 2
user_last_action = {}




@bot.message_handler(commands=['start'])
def get_photo(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    item1 = types.KeyboardButton('mahsulotlar')
    item2 = types.KeyboardButton('informasiya')
    markup.add(item1, item2)
    bot.send_message(message.chat.id, 'Hi', reply_markup=markup)

@bot.message_handler(content_types=['text'])
def bot_menu(message):
    try:
        user_id = message.from_user.id
        current_time = time.time()

        last_time = user_last_action.get(user_id)

        if last_time and current_time - last_time < SPAM_DELAY:
            bot.send_message(
                message.chat.id,
                "⏳ Iltimos, sekinroq  bosing 🙂"
            )
            return

        user_last_action[user_id] = current_time

        if message.chat.type != 'private':
            return

        print(f"Получен текст: '{message.text}'")
        text = message.text.strip().lower()

        if text == 'mahsulotlar':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('shkaf'),
                types.KeyboardButton('odnospalniy'),
                types.KeyboardButton('spalniy garnitur'),
                types.KeyboardButton('orkaga')
        )
            bot.send_message(message.chat.id, 'Katalogdan mebel tanlang', reply_markup=markup)

        elif text == 'shkaf':
            for i in range(1, 34):
                with open(f'media/shkaf/{i}.png', 'rb') as photo:
                    bot.send_photo(message.chat.id, photo, caption='zakaz uchun telefon,📞 +998933468632')
                time.sleep(0.6)
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('odnospalniy'),
                types.KeyboardButton('spalniy garnitur'),
                types.KeyboardButton('orkaga')
        )
            bot.send_message(message.chat.id, 'Katalog zagruzga boliyapti', reply_markup=markup)

        elif text == 'spalniy garnitur':
            for i in range(1, 59):
                with open(f'media/spalniy garnitur/{i}.png', 'rb') as photo:
                    bot.send_photo(message.chat.id, photo, caption='zakaz uchun telefon,📞 +998933468632')
                time.sleep(0.6)
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('odnospalniy'),
                types.KeyboardButton('shkaf'),
                types.KeyboardButton('orkaga')
        )
            bot.send_message(message.chat.id, 'Katalog zagruzga boliyapti', reply_markup=markup)



        elif text == 'odnospalniy':
            for i in range(1, 23):
                with open(f'media/odnospalniy/{i}.png', 'rb') as photo:
                    bot.send_photo(message.chat.id, photo, caption='zakaz uchun telefon,📞 +998933468632')
                time.sleep(0.6)
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(

            types.KeyboardButton('orkaga'),
            types.KeyboardButton('spalniy garniture'),
            types.KeyboardButton('shkaf'),
        )
            bot.send_message(message.chat.id, 'Katalog zagruzga boliyapti', reply_markup=markup)

        elif text == 'informasiya':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('bizning manzil'),
                types.KeyboardButton('zakaz uchun telefon'),
                types.KeyboardButton('orkaga')
        )
            bot.send_message(message.chat.id, 'Bu kanaldan Novinka mebel korishingiz mumkin\nhttps://t.me/Temurshoxmebel', reply_markup=markup)

        elif text == 'orkaga':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('mahsulotlar'),
                types.KeyboardButton('informasiya')
        )
            bot.send_message(message.chat.id, 'Orqaga', reply_markup=markup)

        elif text == 'bizning manzil':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(
                types.KeyboardButton('zakaz uchun telefon'),
                types.KeyboardButton('orkaga')
        )
            bot.send_message(message.chat.id, 'Taylok, 23 Fevral', reply_markup=markup)

        elif text == 'zakaz uchun telefon':
            markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
            markup.add(types.KeyboardButton('orkaga'))
            bot.send_message(message.chat.id, '+998933468632', reply_markup=markup)
    except Exception as e:
        print("❌ ОШИБКА В bot_menu():", e)
        bot.send_message(
            message.chat.id,
            "⚠️ Xatolik yuz berdi.\nIltimos, qayta urinib ko‘ring."
        )

def send_photos(chat_id, folder, count):
    try:
        for i in range(1, count + 1):
            path = f"{folder}/{i}.png"

            if not os.path.exists(path):
                print(f"Нет файла: {path}")
                continue

            with open(path, 'rb') as photo:
                bot.send_photo(chat_id, photo)

            time.sleep(0.7)

    except Exception as e:
        print("❌ ОШИБКА В send_photos():", e)
        bot.send_message(
            chat_id,
            "⚠️ Rasmlarni yuklashda xatolik yuz berdi.")




bot.infinity_polling(
    timeout=10,
    long_polling_timeout=5
)



