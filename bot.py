import os
from openai import OpenAI

def talk_to_hanieh_ai(msg):
    print("📤 Sending to GPT:", msg)
    api_key = os.environ.get("OPENAI_API_KEY")
    print("🔑 API Key:", api_key)

    if not api_key:
        return "API Key پیدا نشد عزیز دلم 🥺"

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "تو هانیه‌بات هستی، با محبت و شیرین حرف بزن."},
                {"role": "user", "content": msg}
            ]
        )
        reply = response.choices[0].message.content.strip()
        print("✅ GPT Answer:", reply)
        return reply
    except Exception as e:
        print("❌ GPT Error:", e)
        return "مشکلی پیش اومده عشقم، نمی‌تونم جواب بدم 😓"
