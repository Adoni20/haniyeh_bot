import json
import os

MEMORY_FILE = "memory.json"

def load_memory(user_id):
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get(str(user_id), [])

def save_to_memory(user_id, user_message, bot_reply):
    if not os.path.exists(MEMORY_FILE):
        data = {}
    else:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)

    history = data.get(str(user_id), [])
    history.append({"user": user_message, "bot": bot_reply})
    data[str(user_id)] = history[-10:]  # فقط ۱۰ پیام آخر

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
