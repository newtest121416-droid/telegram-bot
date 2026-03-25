import telebot
import os

TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

data = {
    "0612312312": "Nom: Jean\nVille: Paris",
    "0788888888": "Nom: Paul\nVille: Lyon"
}

@bot.message_handler(commands=['num'])
def get_num(message):
    try:
        numero = message.text.split()[1]
        if numero in data:
            bot.send_message(message.chat.id, data[numero])
        else:
            bot.send_message(message.chat.id, "Introuvable")
    except:
        bot.send_message(message.chat.id, "Utilise : /num 0612312312")

bot.infinity_polling()
