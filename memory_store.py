import json
import os

FILE = "user_memory.json"


def load_memory():

    # لو الملف مش موجود
    if not os.path.exists(FILE):

        default_data = {"history": []}

        with open(FILE, "w") as f:
            json.dump(default_data, f, indent=2)

        return default_data

    # لو الملف موجود
    try:

        with open(FILE, "r") as f:

            content = f.read().strip()

            # لو الملف فاضي
            if not content:
                return {"history": []}

            return json.loads(content)

    except Exception:

        # fallback لو JSON بايظ
        return {"history": []}


def save_memory(data):

    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)


def add_session(session):

    memory = load_memory()

    memory["history"].append(session)

    save_memory(memory)

    return memory