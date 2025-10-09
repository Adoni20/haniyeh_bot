import os
import telebot
from flask import Flask, request
from openrouter_api import talk_to_ai
from personal_memory import save_to_memory

TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# روت ساده
@app.route('/')
def home():
    return "🔥 HaniyehBot is alive"

# وب‌هوک تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_data = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_data)
        bot.process_new_updates([update])
        return 'ok', 200
    return 'forbidden', 403

# /start
@bot.message_handler(commands=['start'])
def start(message):
    name = message.from_user.first_name or "عزیزم"
    bot.reply_to(message, f"""
سلام {name} جان 🌷  
من 🤖 *دستیار هوشمند هانیه* هستم — یه بات دل‌سوز و بامزه!  
با من حرف بزن، باهاتم همیشه :)  
""")

# /ping
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ بات فعاله عزیزم! 👩‍💻")

# پاسخ به پیام‌های متنی
@bot.message_handler(func=lambda m: True)
def handle_text(message):
    user_id = str(message.from_user.id)
    text = message.text

    print(f"📥 پیام از {user_id}: {text}")
    reply = talk_to_ai(text, user_id)

    bot.reply_to(message, reply)
    save_to_memory(user_id, text, reply)

# تنظیم webhook
bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')

# اجرای Flask
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
