import json
import os

DATABASE_FILE = "data/database.json"


def load_data():
    if not os.path.exists(DATABASE_FILE):
        return {"users": [], "projects": []}

    try:
        with open(DATABASE_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {"users": [], "projects": []}


def save_data(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)