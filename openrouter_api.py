import requests
import os

def talk_to_ai(message):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return "کلید دسترسی به OpenRouter تنظیم نشده 😥"

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "anthropic/claude-3-sonnet",  # می‌تونی تغییرش بدی به gpt-4 یا mistral
                "messages": [
                    {"role": "user", "content": message}
                ]
            }
        )
        return response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("❌ OpenRouter API Error:", e)
        return "یه مشکلی پیش اومده عزیز دلم 💔"
