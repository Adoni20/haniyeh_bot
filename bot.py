import os
import telebot
from flask import Flask, request
from openrouter_api import talk_to_ai  # از فایل openrouter_api.py
from personal_memory import save_to_memory  # از فایل personal_memory.py

# گرفتن توکن از محیط
TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# روت بررسی اتصال
@app.route('/')
def home():
    return "💖 Haniyeh Bot is running perfectly!"

# روت برای webhook تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_data = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_data)
        bot.process_new_updates([update])
        return 'OK', 200
    else:
        return 'Forbidden', 403

# ➤ معرفی رسمی در /start
@bot.message_handler(commands=['start'])
def welcome(message):
    name = message.from_user.first_name
    bot.reply_to(message, f"""
سلام {name} نازنین 🌸  
من 🤖 *دستیار هوشمند هانیه*‌ام — باتی باهوش، صمیمی و همیشه در کنار هانیه 💖

من می‌تونم:
💬 باهات گپ بزنم  
👗 تو انتخاب استایل کمکت کنم  
📊 پیج اینستاگرام رو تحلیل کنم  
🖼️ عکسهاتو بررسی کنم  
🧠 و حرفاتو یادم بمونه تا همیشه کنارتم 😍

فقط کافیه یه چیزی بهم بگی یا دستور `/ping`‌ رو امتحان کن 💬
""")

# ➤ بررسی زنده بودن
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ من زنده‌ام عشقم! گوش به فرمانتم 😘")

# ➤ پاسخ به پیام‌های متنی و ذخیره حافظه
@bot.message_handler(func=lambda msg: True)
def chat(message):
    user_text = message.text
    user_id = str(message.from_user.id)
    print(f"📥 پیام از کاربر: {user_text}")

    try:
        reply = talk_to_ai(user_text, user_id)
        print(f"✅ پاسخ بات: {reply}")
        bot.reply_to(message, reply)

        # ذخیره پیام در حافظه
        save_to_memory(user_id, user_text, reply)

    except Exception as e:
        print("❌ خطا در پاسخ‌دهی:", e)
        bot.reply_to(message, "یه مشکلی پیش اومد عشقم 💔 لطفاً دوباره امتحان کن 😊")

# ➤ webhook
bot.remove_webhook()
bot.set_webhook(url="https://haniyehbot-production.up.railway.app/webhook")

# ➤ اجرای Flask
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
