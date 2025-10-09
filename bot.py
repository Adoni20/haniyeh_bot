import os
import telebot
from flask import Flask, request
from ai_handler import talk_to_hanieh_ai  # اتصال به هوش مصنوعی

# گرفتن توکن ربات از متغیر محیطی
TOKEN = os.environ.get("TELEGRAM_TOKEN")
if not TOKEN:
    raise ValueError("❌ TELEGRAM_TOKEN not found in environment variables")

bot = telebot.TeleBot(TOKEN)

# تنظیم Flask برای Webhook
app = Flask(__name__)

# مسیر اصلی برای تست
@app.route('/')
def home():
    return "🌸 Haniyeh's Bot is alive and running on Railway!"

# مسیر Webhook برای دریافت پیام‌های تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return ''
    else:
        return 'Invalid request', 403

# پاسخ به دستور /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام عشقم 💖 من دستیار هوشمند هانیه‌ام! بگو ببینم امروز قراره چی‌کار کنیم؟ 😍")

# پاسخ به همه پیام‌ها با کمک هوش مصنوعی
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    user_message = message.text
    bot.send_chat_action(message.chat.id, 'typing')  # نشون میده داره تایپ می‌کنه 😄
    reply = talk_to_hanieh_ai(user_message)
    bot.reply_to(message, reply)

# تنظیم Webhook
bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')

# اجرای برنامه روی سرور Railway
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

