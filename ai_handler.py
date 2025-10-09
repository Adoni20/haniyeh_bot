import os
import openai

openai.api_key = os.environ.get("OPENAI_API_KEY")

def talk_to_hanieh_ai(message):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "تو دستیار اختصاصی و صمیمی هانیه هستی."},
                {"role": "user", "content": message}
            ]
        )
        return response["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("ERROR:", e)
        return "یه مشکلی پیش اومده عشقم 💕"

