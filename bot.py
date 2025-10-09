import os
import telebot
from flask import Flask, request
from openrouter_api import talk_to_ai

# گرفتن توکن از محیط
TOKEN = os.getenv("TELEGRAM_TOKEN")  # مطمئن شو در Railway تعریف شده
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# روت ساده برای بررسی
@app.route('/')
def home():
    return "🎀 HaniyehBot is alive!"

# Webhook تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_data = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_data)
        bot.process_new_updates([update])
        return 'OK', 200
    return 'Invalid request', 403

# معرفی در /start
@bot.message_handler(commands=['start'])
def welcome(message):
    name = message.from_user.first_name
    bot.reply_to(message, f"""
سلام {name} عزیزم 💖  
من *دستیار هوشمند هانیه* هستم 🤖 یه دوست وفادار، شیرین و باهوش 🎀  
با من می‌تونی درد دل کنی، مشورت بگیری، اطلاعات بپرسی و خوش بگذرونی ✨  
بزن بریم 😍
""")

# تست در /ping
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "پینگ گرفتم عزیزم! 💫 من فعالم ✅")

# هندل پیام‌های متنی
@bot.message_handler(func=lambda m: True)
def handle_all_messages(message):
    user_text = message.text
    print("📨 پیام کاربر:", user_text)

    reply = talk_to_ai(user_text)

    print("🤖 پاسخ بات:", reply)
    bot.reply_to(message, reply or "یه مشکلی پیش اومده عزیز دلم 😭")

# تنظیم Webhook
bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')

# اجرای Flask
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
