import os
import requests

def talk_to_ai(user_message):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        print("❌ کلید API موجود نیست!")
        return "🔑 کلید OpenRouter پیدا نشد عزیزم 😥"

    print("📤 ارسال پیام به OpenRouter...")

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
                            "تو یک دستیار هوشمند و بامحبت به‌نام «دستیار هانیه» هستی 💖 "
                            "با زبان فارسی، لحن دوستانه، شوخ و دخترونه صحبت کن 😍 "
                            "مثل یه دوست همیشه همراه و مهربون باش! ✨"
                        )
                    },
                    {
                        "role": "user",
                        "content": user_message
                    }
                ]
            }
        )

        print("📥 وضعیت پاسخ:", response.status_code)

        if response.status_code != 200:
            return "❌ مشکلی در پاسخ از مدل پیش اومد 💔 لطفاً بعداً امتحان کن."

        data = response.json()
        reply = data["choices"][0]["message"]["content"].strip()

        print("✅ پاسخ مدل:", reply)

        return reply

    except Exception as e:
        print("❌ خطای اتصال به API:", e)
        return "یه مشکلی پیش اومده عزیز دلم 😭"
