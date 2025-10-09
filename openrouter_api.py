import os
import requests
from personal_memory import load_memory

def talk_to_ai(user_message, user_id):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "🔐 کلید OpenRouter پیدا نشده 😥"

    chat_history = load_memory(user_id)
    history_msgs = []
    for pair in chat_history:
        history_msgs.append({"role": "user", "content": pair["user"]})
        history_msgs.append({"role": "assistant", "content": pair["bot"]})

    messages = [
        {
            "role": "system",
            "content": (
                "تو دستیار هوشمند و صمیمی هانیه هستی 🤖💖 "
                "همیشه با زبان فارسی و خیلی مهربون جواب بده 😍✨ "
                "رفتارت دوستانه و دخترونه‌ست، حرفای قبلی رو یادت بمونه."
            )
        }
    ] + history_msgs + [
        {"role": "user", "content": user_message}
    ]

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "anthropic/claude-3-sonnet",
                "messages": messages
            }
        )

        if response.status_code != 200:
            print("❌ خطای API:", response.status_code)
            return "یه مشکلی پیش اومده با مدل هوش مصنوعی 💔"

        data = response.json()
        reply = data["choices"][0]["message"]["content"].strip()
        print("✅ پاسخ مدل:", reply)
        return reply

    except Exception as e:
        print("❌ خطا در تماس با OpenRouter:", e)
        return "خطایی پیش اومد عزیزم 😭"
