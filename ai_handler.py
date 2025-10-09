import os
from openai import OpenAI

# گرفتن API Key از محیط
api_key = os.environ.get("OPENAI_API_KEY")

# درست کردن client (نباید هیچ پارامتر اضافی بدی)
client = OpenAI(api_key=api_key)

def talk_to_hanieh_ai(message):
    try:
        print("📤 در حال ارسال پیام به GPT:", message)
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "تو دستیار اختصاصی و صمیمی هانیه هستی. با لحن دوستانه جواب بده."},
                {"role": "user", "content": message}
            ]
        )
        answer = response.choices[0].message.content.strip()
        print("✅ پاسخ GPT:", answer)
        return answer
    except Exception as e:
        print("❌ خطا از GPT:", e)
        return "یه مشکلی پیش اومده عشقم 💕"

# تست لوکال
if __name__ == "__main__":
    print(talk_to_hanieh_ai("سلام عزیزم 💖"))
