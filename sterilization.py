import json
import os
from datetime import datetime
from database import read_number
from equipment import load_equipment, find_equipment, print_equipment

FILE_NAME = "sterilization.json"


def load_data():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []

    except (json.JSONDecodeError, IOError):
        print("Error loading sterilization data!")
        return []


def save_data(data):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True

    except (IOError, TypeError):
        print("Error saving data!")
        return False


def generate_sterilization_id(data):
    numbers = []

    for record in data:
        record_id = record.get("sterilization_id", "")

        if record_id.startswith("ST"):
            try:
                numbers.append(int(record_id[2:]))
            except ValueError:
                continue

    new_number = max(numbers, default=0) + 1
    return f"ST{new_number:03d}"


def add_sterilization():
    data = load_data()

    items = load_equipment()
    print_equipment(items)
    item = find_equipment(items, read_number("Enter Equipment ID: "))

    if item is None:
        print("Equipment not found!")
        return

    equipment_id = str(item["id"])
    equipment_name = item["name"]
    responsible_person = input("Enter Responsible Person: ").strip()
    sterilization_date = input("Enter Date (YYYY-MM-DD): ").strip()

    if not all([
        equipment_id,
        equipment_name,
        responsible_person,
        sterilization_date
    ]):
        print("All fields are required!")
        return

    try:
        datetime.strptime(sterilization_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    status = input(
        "Enter Status (Pending/Completed): "
    ).strip().capitalize()

    if status not in ["Pending", "Completed"]:
        print("Invalid status!")
        return

    record = {
        "sterilization_id": generate_sterilization_id(data),
        "equipment_id": equipment_id,
        "equipment_name": equipment_name,
        "responsible_person": responsible_person,
        "sterilization_date": sterilization_date,
        "status": status
    }

    data.append(record)

    if save_data(data):
        print("Sterilization record added successfully!")
        print("Sterilization ID:", record["sterilization_id"])


def view_sterilization():
    data = load_data()

    if not data:
        print("No sterilization records found.")
        return

    for record in data:
        print("\n-----------------------------")

        for key, value in record.items():
            print(f"{key}: {value}")

        print("-----------------------------")


def search_sterilization():
    data = load_data()

    equipment_id = input("Enter Equipment ID: ").strip()

    found = False

    for record in data:
        if record.get("equipment_id") == equipment_id:
            print("\nSterilization Record Found:")
            for key, value in record.items():
                print(f"{key}: {value}")

            found = True

    if not found:
        print("Record not found.")


def update_sterilization_status():
    data = load_data()

    sterilization_id = input(
        "Enter Sterilization ID: "
    ).strip()

    for record in data:
        if record.get("sterilization_id") == sterilization_id:

            new_status = input(
                "Enter New Status (Pending/Completed): "
            ).strip().capitalize()

            if new_status not in ["Pending", "Completed"]:
                print("Invalid status!")
                return

            record["status"] = new_status

            if save_data(data):
                print("Status updated successfully!")

            return

    print("Sterilization record not found.")


def sterilization_menu():
    while True:
        print("\n===== Sterilization Management =====")
        print("1. Add Sterilization Record")
        print("2. View Sterilization Records")
        print("3. Search Sterilization Record")
        print("4. Update Sterilization Status")
        print("5. Back")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_sterilization()

            elif choice == 2:
                view_sterilization()

            elif choice == 3:
                search_sterilization()

            elif choice == 4:
                update_sterilization_status()

            elif choice == 5:
                break

            else:
                print("Invalid choice! Choose from 1 to 5.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    sterilization_menu()





