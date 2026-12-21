# Equipment Management
from database import load_data, save_data, next_id, read_number

FILE_NAME = "equipment.json"

DEFAULT_EQUIPMENT = [
    {"id": 1, "name": "Electric Wheelchair", "daily_rate": 100.0, "quantity": 3},
    {"id": 2, "name": "Hospital Bed", "daily_rate": 150.0, "quantity": 3},
    {"id": 3, "name": "Walker", "daily_rate": 20.0, "quantity": 8},
    {"id": 4, "name": "Crutches", "daily_rate": 15.0, "quantity": 10},
    {"id": 5, "name": "Oxygen Concentrator", "daily_rate": 120.0, "quantity": 4},
    {"id": 6, "name": "Nebulizer", "daily_rate": 30.0, "quantity": 6},
    {"id": 7, "name": "Suction Machine", "daily_rate": 60.0, "quantity": 4},
    {"id": 8, "name": "Patient Lift", "daily_rate": 130.0, "quantity": 2},
]


def load_equipment():
    return load_data(FILE_NAME, [dict(item) for item in DEFAULT_EQUIPMENT])


def save_equipment(items):
    return save_data(FILE_NAME, items)


def find_equipment(items, equipment_id):
    for item in items:
        if item["id"] == equipment_id:
            return item
    return None


def print_equipment(items):
    if not items:
        print("No equipment found.")
        return
    print(f"{'ID':<5}{'NAME':<25}{'RATE/DAY':<12}{'AVAILABLE'}")
    for item in items:
        print(f"{item['id']:<5}{item['name']:<25}{item['daily_rate']:<12}{item['quantity']}")


def add_equipment():
    items = load_equipment()
    name = input("Equipment name: ").strip()
    if not name:
        print("Name is required!")
        return
    if any(i["name"].lower() == name.lower() for i in items):
        print("Equipment already exists!")
        return
    rate = read_number("Daily rate: ", float, 1)
    quantity = read_number("Quantity: ")
    items.append({"id": next_id(items), "name": name,
                  "daily_rate": rate, "quantity": quantity})
    if save_equipment(items):
        print("Equipment added!")


def search_equipment():
    keyword = input("Search by name: ").strip().lower()
    print_equipment([i for i in load_equipment() if keyword in i["name"].lower()])


def update_equipment():
    items = load_equipment()
    item = find_equipment(items, read_number("Equipment ID: "))
    if item is None:
        print("ID not found.")
        return
    item["daily_rate"] = read_number("New daily rate: ", float, 1)
    item["quantity"] = read_number("New available quantity: ")
    if save_equipment(items):
        print("Equipment updated!")


def delete_equipment():
    items = load_equipment()
    item = find_equipment(items, read_number("Equipment ID: "))
    if item is None:
        print("ID not found.")
        return
    for rental in load_data("rentals.json"):
        if rental["equipment_id"] == item["id"] and rental["status"] == "Active":
            print("Cannot delete: this equipment is currently rented.")
            return
    items.remove(item)
    if save_equipment(items):
        print("Equipment deleted!")


def equipment_menu():
    while True:
        print("\nEquipment Management")
        print("1. Add Equipment")
        print("2. View Equipment")
        print("3. Search Equipment")
        print("4. Update Equipment")
        print("5. Delete Equipment")
        print("6. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_equipment()
        elif choice == "2":
            print_equipment(load_equipment())
        elif choice == "3":
            search_equipment()
        elif choice == "4":
            update_equipment()
        elif choice == "5":
            delete_equipment()
        elif choice == "6":
            break
        else:
            print("Invalid choice!")




