import json
import os

def load_json(filepath):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_json(filepath, data):
    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)