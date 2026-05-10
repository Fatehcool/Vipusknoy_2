import telebot
import sqlite3
from config import token
import telebot
import requests
import json

bot = telebot.TeleBot(token) 

@bot.message_handler(commands=['vopros'])
def send_answer(message):
    que = message.text.replace('/vopros', '')
    response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": "Bearer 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",
        "Content-Type": "application/json",
        "HTTP-Referer": "<YOUR_SITE_URL>", # Optional. Site URL for rankings on openrouter.ai.
        "X-OpenRouter-Title": "<YOUR_SITE_NAME>", # Optional. Site title for rankings on openrouter.ai.
    },
    data=json.dumps({
        "model": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
        "messages": [
        {
            "role": "user",
            "content": [
            {
                "type": "text",
                "text": que
            },
            ]
        }
        ]
    })
    )
    bot.reply_to(message, response.json()['choices'][0]['message']['content'])


@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет!👋 Я Телеграмм-бот для технической поддержки магазина в котором ты можешь купить все (жалкая пародия IKEA).Напиши команду /help что бы я показал тебе все возможно используемые команды и дай угадаю ты сейчавс скажешь почему он не мог бы это написать все в одной команде😭. ЭСТЕТИКА НЕ ПОЗВОЛЯЕТ💀.Дальше это уже текст админам.Привет админ у тебя есть команды типа mute,kick,banи тд.")

@bot.message_handler(commands=['help'])
def start(message):
    bot.reply_to(message, "Я думал ты уже не напишешь это😒.Вот все используемые команды 🤗: start,help(почему они здесь),vopros(после этой команды нужно записать свой вопрос),gotovie_otveti")

"""Как оформить заказ? / Как узнать статус моего заказа?
 / Что делать, если товар пришел поврежденным? / Как связаться с вашей технической поддержкой?/Как узнать информацию о доставке?"""
@bot.message_handler(commands=['gotovie_otveti'])
def start(message):
    bot.reply_to(message, '''Вот тебе готовые ответы просто напиши один из этих запросов БЕЗ СЛЕША И БЕЗ /vopros он работает сам по себе Как оформить заказ? / Как узнать статус моего заказа?
 / Что делать, если товар пришел поврежденным? / Как связаться с вашей технической поддержкой?/Как узнать информацию о доставке? ''')

@bot.message_handler(content_types=['text'])
def send_gen_photo(msg):
    if msg.text == 'Как оформить заказ?':
        bot.send_message(msg.chat.id, 'Для оформления заказа, пожалуйста, выберите интересующий вас товар и нажмите кнопку "Добавить в корзину", затем перейдите в корзину и следуйте инструкциям для завершения покупки.🤗')

    if msg.text == 'Как узнать статус моего заказа?':
        bot.send_message(msg.chat.id, '''Вы можете узнать статус вашего заказа, войдя в свой аккаунт на нашем сайте и перейдя в раздел "Мои заказы". Там будет указан текущий статус вашего заказа.🤗
''')
        


    if msg.text == 'Что делать, если товар пришел поврежденным?':
        bot.send_message(msg.chat.id, '''При получении поврежденного товара, пожалуйста, сразу свяжитесь с нашей службой поддержки и предоставьте фотографии повреждений. Мы поможем вам с обменом или возвратом товара.🤗
''')
        


    if msg.text == 'Как связаться с вашей технической поддержкой?':
        bot.send_message(msg.chat.id, '''Вы можете связаться с нашей технической поддержкой через телефон на нашем сайте или написать нам в чат-бота.🤗
''')
        


    if msg.text == 'Как узнать информацию о доставке?':
        bot.send_message(msg.chat.id, 'Информацию о доставке вы можете найти на странице оформления заказа на нашем сайте. Там указаны доступные способы доставки и сроки.🤗')
    save_message(msg.from_user,msg.text)
    bot.send_message(msg.chat.id, 'ваш запрос сохранен✅🤗')

conn = sqlite3.connect("messages.db", check_same_thread=False) 
cursor = conn.cursor()



cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    username TEXT,
    message TEXT
)
""")

conn.commit()

def save_message(user, text):
    cursor.execute(
        "INSERT INTO logs (user_id, username, message) VALUES (?, ?, ?)",
        (user.id, user.username, text)
    )
    conn.commit()



bot.infinity_polling()
