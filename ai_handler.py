import requests
import os

def talk_to_hanieh_ai(message):
    # اینجا فرض می‌کنیم در آینده endpoint اختصاصی تو ساخته میشه
    # فعلاً از یک مدل رایگان برای شبیه‌سازی استفاده می‌کنیم
    try:
        url = "https://api.monkedev.com/fun/chat"
        params = {"msg": message, "uid": "haniyeh_bot"}
        response = requests.get(url, params=params)
        data = response.json()
        return data.get("response", "نمی‌دونم چی بگم عزیزم 😅")
    except Exception as e:
        return "یه مشکلی پیش اومده عشقم 💕"
