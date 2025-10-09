import json
import os

MEMORY_FILE = "memory.json"

def load_memory(user_id):
    if not os.path.exists(MEMORY_FILE):
        return []
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data.get(str(user_id), [])
    except Exception as e:
        print("❌ خطا در خواندن حافظه:", e)
        return []

def save_to_memory(user_id, user_message, bot_reply):
    if not os.path.exists(MEMORY_FILE):
        data = {}
    else:
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except:
            data = {}

    history = data.get(str(user_id), [])
    history.append({"user": user_message, "bot": bot_reply})
    data[str(user_id)] = history[-10:]

    try:
        with open(MEMORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"💾 حافظه ذخیره شد برای کاربر {user_id}")
    except Exception as e:
        print("❌ خطا در ذخیره حافظه:", e)
