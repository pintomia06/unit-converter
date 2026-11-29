
import json
import os

FILE = "history.json"

def load_history():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)

def save_history(history):
    with open(FILE, "w") as f:
        json.dump(history, f, indent=4)

def add_history(history, text):
    history.insert(0, text)

    if len(history) > 30:
        history.pop()

    save_history(history)

    return history