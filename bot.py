import os
import telebot
from flask import Flask, request

# خواندن توکن از متغیر محیطی
TOKEN = os.environ.get("TELEGRAM_TOKEN")
if not TOKEN:
    raise ValueError("TELEGRAM_TOKEN not found in environment variables")
bot = telebot.TeleBot(TOKEN)

# تنظیم Flask برای Webhook
app = Flask(__name__)

# مسیر Webhook
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return ''
    else:
        return 'Error', 403

# مسیر تست برای چک کردن سرور
@app.route('/')
def home():
    return "Haniyeh's Bot is running!"

# دستورات ربات (مثال)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام! من ربات هانیه‌ام! 🌸")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

# تنظیم Webhook
bot.remove_webhook()  # حذف Webhook قبلی
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')

# راه‌اندازی سرور
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

# راه‌اندازی سرور
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
