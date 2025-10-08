import telebot
import os
from ai_handler import talk_to_hanieh_ai

bot = telebot.TeleBot(os.environ['TELEGRAM_TOKEN'])

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام خوشگل من 🌸 من دستیار هوشمند هانیه‌ام 😍 چی برات انجام بدم؟")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_input = message.text
    reply = talk_to_hanieh_ai(user_input)
    bot.reply_to(message, reply)

bot.polling()
