import openai
import os

openai.api_key = os.environ.get('OPENAI_API_KEY')

def talk_to_hanieh_ai(message):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": message}]
        )
        return response["choices"][0]["message"]["content"]
    except Exception as e:
        print("ERROR:", e)  # برای لاگ در Railway
        return "یه مشکلی پیش اومده عشقم 💕"

