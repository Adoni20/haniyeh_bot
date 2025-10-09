import os
import telebot
from flask import Flask, request
from ai_handler import talk_to_hanieh_ai

TOKEN = os.environ.get("TELEGRAM_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK', 200
    else:
        return 'Invalid request', 403

@app.route('/')
def home():
    return "💖 Haniyeh Bot is running perfectly!"

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام عشقم 🌸 من هانیه‌باتم، بگو چی کم داری؟ 😘")

@bot.message_handler(func=lambda message: True)
def chat_ai(message):
    user_text = message.text
    reply = talk_to_hanieh_ai(user_text)
    bot.reply_to(message, reply)

bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')
print("Loaded OpenAI key:", os.getenv("OPENAI_API_KEY"))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
