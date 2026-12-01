import requests
from bs4 import BeautifulSoup
import telebot
import time

TOKEN = ''
bot = telebot.TeleBot(TOKEN)
URL = ''
def get_books():
    print("Ищу книги на Лабиринте...")
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    try:
        response = requests.get(URL, headers=headers, timeout=30)
        if response.status_code != 200:
            return f"Лабиринт заблокирован! Код: {response.status_code}"
        soup = BeautifulSoup(response.text, 'html.parser')
        items = soup.find_all('a', class_='cover')
        if not items:
            return "КНИГИ НЕ ОБНАРУЖЕНЫ."
        result = "Названия книг:\n\n"
        for item in items[:5]:
            title = item.get('title')
            if title:
                result += f"- {title}\n"
        return result
    except Exception as e:
        return f"Ошибка парсинга: {e}"
@bot.message_handler(commands=['start'])
def start_message(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "Приветсвую! Присылаю данные...")
    books = get_books()
    bot.send_message(chat_id, f"Вот что нашлось:\n\n{books}")
    bot.send_message(chat_id, "Теперь я буду присылать тебе книги каждый час!")
    while True:
        time.sleep(3600)
        books = get_books()
        try:
            bot.send_message(chat_id, f"Свежие книги:\n\n{books}")
        except Exception as e:
            print(f"Не смог отправить сообщение: {e}")
print("Бот запущен в Telegram. Напишите в бот /start")
bot.polling(none_stop=True)