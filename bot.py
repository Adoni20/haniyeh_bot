import os
import telebot
from flask import Flask, request
from ai_handler import talk_to_hanieh_ai

# گرفتن توکن از متغیر محیطی
TOKEN = os.getenv("TELEGRAM_TOKEN")  # یا TELEGRAM_BOT_TOKEN، بسته به متغیری که ست کردی

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# روت تست زنده بودن
@app.route('/')
def home():
    return "💖 Haniyeh Bot is running perfectly!"

# روت برای وب‌هوک تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK', 200
    else:
        return 'Invalid request', 403

# هندلر دستور /start
@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "سلام عشقم 💕 من هانیه‌باتم! هر چی خواستی، بگو باهاتم 😘")

# دستور تست زنده بودن
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ زنده‌ام عشقم!")

# هندلر همه پیام‌ها
@bot.message_handler(func=lambda msg: True)
def chat_with_ai(message):
    print("📥 پیام از کاربر:", message.text)
    reply = talk_to_hanieh_ai(message.text)
    bot.reply_to(message, reply)

# ست webhook برای تلگرام (متناسب با Railway)
bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')  # آدرس دامنه Railway تو

# اجرای Flask روی پورت 8080
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
