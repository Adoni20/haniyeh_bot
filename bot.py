import os
import time
import telebot

# 🔒 توکن از محیط سیستم می‌خونه، نه کد
TOKEN = os.environ.get("TELEGRAM_TOKEN")

if not TOKEN:
    raise Exception("توکن ربات در Environment Variable 'TELEGRAM_TOKEN' پیدا نشد!")

bot = telebot.TeleBot(TOKEN)

# --- دستورات ربات ---
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "سلام هانیه! 🌸 من دستیار تلگرامی‌ات هستم. بگو امروز چی برات انجام بدم؟")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"دریافت شد: {message.text}")

print("ربات با موفقیت اجرا شد ✅")

# --- حلقه اصلی ---
while True:
    try:
        bot.polling(none_stop=True)
    except Exception as e:
        print("خطا:", e)
        time.sleep(10)
