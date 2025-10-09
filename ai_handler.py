import os
from openai import OpenAI

def talk_to_hanieh_ai(message):
    try:
        client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "تو دستیار اختصاصی و صمیمی هانیه هستی. با لحن دوستانه جواب بده."},
                {"role": "user", "content": message}
            ]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("ERROR:", e)
        return "یه مشکلی پیش اومده عشقم 💕"
if __name__ == "__main__":
    print(talk_to_hanieh_ai("سلام عشقم! امروز حالت چطوره؟"))
