import random
from config import TOKEN
from logic import gen_pass
import telebot
import os
# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot(TOKEN)
eco_sovets = ["Используйте многоразовые сумки вместо палстиковых пакетов",
             "Бережно использовать воду. Закрывайте кран, пока чистите зубы или намыливаете посуду.",
             "Пересмотреть потребление. Покупать меньше, но более качественное, отказываться от лишней упаковки и вещей «на один сезон».",
             "Пользоваться экологичным транспортом. Ходить пешком или передвигаться на велосипеде на короткие расстояния. Если пользоваться автомобилем, пробовать каршеринг или подвозить коллег.",
             "Сажать деревья, участвовать в субботниках, сдавать макулатуру и пластик, волонтёрствовать в экологических проектах",
             "Сортируйте мусор и сдавайте его на переработку.",
             "Выключайте свет и электроприборы, когда они не нужны."]
memes = os.listdir("./img")
@bot.message_handler(commands=['start'])

def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['ecosovet'])
def send_eco_sovet(message):
    sovet = random.choice(eco_sovets)
    bot.reply_to(message, sovet)

@bot.message_handler(commands=['pass'])
def send_pass(message):
    words = message.text.split()
    if len(words) == 2:    
        result = gen_pass(int(words [1]))
    else:
        result = gen_pass(8)
    bot.reply_to(message, f"Ваш пароль : {result}")

@bot.message_handler(commands=['meme'])
def send_meme(message):
    words = message.text.split()
    if len(words) == 2:
        if int(words[1]) <= len(memes):
            with open(f"./img/{memes[int(words[1]) - 1]}","rb") as f:
                bot.send_photo(message.chat.id, f)
                return
    with open(f"./img/{random.choice(memes)}","rb") as f:
                bot.send_photo(message.chat.id, f)



@bot.message_handler(commands=['heh'])
def send_heh(message):
    count_heh = int(message.text.split()[1]) if len(message.text.split()) > 1 else 5
    bot.reply_to(message, "he" * count_heh)
     
@bot.message_handler(commands=['help'])
def send_help(message):
    help_text = (
        "/start - начать работу с ботом\n"
        "/hello - приветствие\n"
        "/bye - прощание\n"
        "/pass [длина] - сгенерировать пароль длиной от 8 по умолчанию или указанной\n"
        "/heh [число] - повторить 'he' указанное раз число \n"
    )
    bot.reply_to(message, help_text)

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


bot.polling()