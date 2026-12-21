# Home Delivery Management
from database import load_data, save_data, next_id, read_number

FILE_NAME = "deliveries.json"
STATUSES = ["Pending", "On the way", "Delivered"]


def add_delivery():
    rental_id = read_number("Rental ID: ")
    rental = None
    for r in load_data("rentals.json"):
        if r["id"] == rental_id and r["status"] == "Active":
            rental = r
    if rental is None:
        print("No active rental with this ID.")
        return
    address = input("Delivery address: ").strip()
    if not address:
        print("Address is required!")
        return
    deliveries = load_data(FILE_NAME)
    deliveries.append({"id": next_id(deliveries), "rental_id": rental_id,
                       "customer": rental["customer"], "address": address,
                       "status": "Pending"})
    if save_data(FILE_NAME, deliveries):
        print("Delivery added!")


def view_deliveries():
    deliveries = load_data(FILE_NAME)
    if not deliveries:
        print("No deliveries yet.")
    for d in deliveries:
        print(d["id"], "- Rental", d["rental_id"], "-", d["customer"], "-",
              d["address"], "-", d["status"])


def update_delivery_status():
    deliveries = load_data(FILE_NAME)
    delivery_id = read_number("Delivery ID: ")
    for d in deliveries:
        if d["id"] == delivery_id:
            print("1. Pending  2. On the way  3. Delivered")
            choice = read_number("New status: ", int, 1)
            if choice > len(STATUSES):
                print("Invalid status!")
                return
            d["status"] = STATUSES[choice - 1]
            if save_data(FILE_NAME, deliveries):
                print("Status updated!")
            return
    print("Delivery not found.")


def delivery_menu():
    while True:
        print("\nHome Delivery Management")
        print("1. Add Delivery")
        print("2. View Deliveries")
        print("3. Update Delivery Status")
        print("4. Back")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_delivery()
        elif choice == "2":
            view_deliveries()
        elif choice == "3":
            update_delivery_status()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")




