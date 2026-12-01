import requests
from bs4 import BeautifulSoup
import telebot
import time
import datetime
from telebot import apihelper

TOKEN = ''
bot = telebot.TeleBot(TOKEN)
URL = ''
apihelper.proxy = {'https': 'socks5://127.0.0.1:1080'}
def get_weather():
    headers = {'User-Agent': 'Mozilla/5.0'}
    try:
        response = requests.get(URL, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')
        paragraphs = soup.find_all('p')
        for p in paragraphs:
            text = p.text.strip().replace('\xa0', ' ')
            if "температура" in text.lower() and "наблюдалась" in text.lower():
                return text
        return "Данные о погоде не найдены."
    except Exception as e:
        return f"Ошибка при получении данных: {e}"
@bot.message_handler(commands=['start'])
def start_message(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Привет, внучок! Я на связи. Сейчас узнаю погоду...")
    weather = get_weather()
    bot.send_message(chat_id, f"Погода: {weather}")
    bot.send_message(chat_id, "Теперь я буду присылать её каждый час!")
    while True:
        time.sleep(3600)
        weather = get_weather()
        try:
            bot.send_message(chat_id, f"Свежая погода: {weather}")
        except Exception as e:
            print(f"Не смог отправить сообщение: {e}")
print("Бот запущен и слушает Телеграм! Напиши ему /start с телефона.")
bot.polling(none_stop=True)