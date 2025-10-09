import os
import telebot
from flask import Flask, request
from openrouter_api import talk_to_ai  # تابع اتصال به هوش‌مصنوعی

# گرفتن توکن از Environment
TOKEN = os.getenv("TELEGRAM_TOKEN")  # مطمئن شو توی Railway این متغیر تعریف شده باشه
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# روت زنده بودن
@app.route('/')
def home():
    return "💖 Haniyeh Bot is running perfectly!"

# وب‌هوک تلگرام
@app.route('/webhook', methods=['POST'])
def webhook():
    if request.headers.get('content-type') == 'application/json':
        json_string = request.get_data().decode('utf-8')
        update = telebot.types.Update.de_json(json_string)
        bot.process_new_updates([update])
        return 'OK', 200
    else:
        return 'Invalid request', 403

# ✅ معرفی رسمی در /start
@bot.message_handler(commands=['start'])
def welcome(message):
    name = message.from_user.first_name  # گرفتن اسم کاربر از تلگرام (اختیاری)
    
    bot.reply_to(message, f"""
سلام {name} عزیزم 🌸  
من 🤖 *دستیار هوشمند هانیه* هستم — یه بات مهربون، باهوش و همیشه در دسترس 💕  
طراحی شدم برای اینکه مثل یه دوست صمیمی کنارت باشم ✨

من می‌تونم:

👗 توی انتخاب لباس و استایل کمکت کنم  
📊 پیج اینستاگرامت رو برات تحلیل کنم  
🖼️ نظرم رو درباره عکسهات بگم  
📝 چیزایی که می‌خوای رو به ذهنم بسپارم  
😊 و همیشه با لحن قشنگ و پرانرژی جوابتو بدم

بزن بریم... من آماده‌م! 😍  
برای تست زنده بودنم، بزن `/ping`  
یا یه چیزی دلخواه بهم بنویس 💬
""")

# ✅ تست زنده بودن
@bot.message_handler(commands=['ping'])
def ping(message):
    bot.reply_to(message, "✅ من زنده‌ام عزیز دلم 😘 گوش به فرمان 🌸")

# ✅ هندلر پیام‌های متنی (ارسال به Claude)
@bot.message_handler(func=lambda msg: True)
def chat_with_ai(message):
    print("📥 پیام از کاربر:", message.text)
    reply = talk_to_ai(message.text)
    bot.reply_to(message, reply)

# ✅ ست کردن Webhook (برای Railway یا هر هاست)
bot.remove_webhook()
bot.set_webhook(url='https://haniyehbot-production.up.railway.app/webhook')  # آدرس دامنه‌ت این باشه

# ✅ اجرای Flask در پورت مناسب Railway
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
