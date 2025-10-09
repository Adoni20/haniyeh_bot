import os
import requests

def talk_to_ai(user_message):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "🔐 کلید OpenRouter پیدا نشد عزیز دلم 😥"

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "anthropic/claude-3-sonnet",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "تو دستیار هانیه هستی 🦋 دستیار مهربون و دوست‌داشتنی هانیه 😊 "
                            "با لحن صمیمی، عاشقانه و کمی با نمک جواب بده 😍 "
                            "اگر کاربر ناراحته، سعی کن آرومش کنی 💕 "
                            "به فارسی جواب بده و از ایموجی‌های دخترونه ✨ زیاد استفاده کن."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ]
            }
        )

        if response.status_code != 200:
            print(f"❌ خطا در پاسخ API | کد: {response.status_code}")
            return "یه مشکلی پیش اومده با سرور 🤕 لطفاً بعداً دوباره امتحان کن."

        data = response.json()

        if "choices" not in data or not data["choices"]:
            return "پاسخی از مدل هوش مصنوعی دریافت نشد 😞"

        return data["choices"][0]["message"]["content"].strip()

    except Exception as e:
        print("❌ OpenRouter API Error:", e)
        return "یه مشکلی پیش اومده عزیزم 💔"
