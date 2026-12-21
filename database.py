# Data Storage Management
import json
import os


def load_data(file_name, default=None):
    """Read a list from a JSON file. Return default if missing or broken."""
    if default is None:
        default = []
    if not os.path.exists(file_name):
        return default
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else default
    except (ValueError, OSError):
        print("Error loading", file_name)
        return default


def save_data(file_name, data):
    try:
        with open(file_name, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("Error saving", file_name)
        return False


def next_id(records):
    return max([r["id"] for r in records], default=0) + 1


def read_number(message, number_type=int, minimum=0):
    """Keep asking until the user enters a valid number."""
    while True:
        try:
            value = number_type(input(message).strip())
            if minimum <= value < float("inf"):
                return value
        except ValueError:
            pass
        print("Invalid number, try again (minimum", str(minimum) + ").")




