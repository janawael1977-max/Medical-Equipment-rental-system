# Rental Management
from database import load_data, save_data, next_id, read_number
from equipment import load_equipment, save_equipment, find_equipment, print_equipment
from customers import list_customers, print_customers

FILE_NAME = "rentals.json"


def calculate_rental_cost(daily_rate, days):
    total = daily_rate * days
    if days >= 7:
        total = total * 0.9  # خصم 10% لو 7 أيام أو أكتر
    return round(total, 2)


def view_inventory():
    print("\nAvailable Equipment:")
    print_equipment(load_equipment())


def create_rental():
    print_customers()
    customer_id = read_number("Customer ID: ")
    customer = None
    for c in list_customers():
        if c["id"] == customer_id:
            customer = c
    if customer is None:
        print("Customer not found! Add the customer first.")
        return

    view_inventory()
    items = load_equipment()
    item = find_equipment(items, read_number("Equipment ID: "))
    if item is None or item["quantity"] <= 0:
        print("Equipment not available!")
        return

    days = read_number("Days: ", int, 1)
    rentals = load_data(FILE_NAME)
    rental = {
        "id": next_id(rentals),
        "customer_id": customer["id"],
        "customer": customer["name"],
        "equipment_id": item["id"],
        "equipment": item["name"],
        "rate": item["daily_rate"],
        "days": days,
        "total": calculate_rental_cost(item["daily_rate"], days),
        "status": "Active",
    }
    item["quantity"] -= 1
    rentals.append(rental)
    if save_data(FILE_NAME, rentals) and save_equipment(items):
        print("Rental created! ID:", rental["id"], "| Total:", rental["total"])


def view_rentals():
    rentals = load_data(FILE_NAME)
    if not rentals:
        print("No rentals yet.")
        return
    for r in rentals:
        print(r["id"], "-", r["customer"], "-", r["equipment"], "-",
              r["total"], "EGP -", r["status"])


def return_equipment():
    rentals = load_data(FILE_NAME)
    target_id = read_number("Enter Rental ID: ")
    for r in rentals:
        if r["id"] == target_id:
            if r["status"] == "Returned":
                print("Already returned!")
                return
            actual_days = read_number("Actual days used: ", int, 1)
            if actual_days > r["days"]:
                late_fee = (actual_days - r["days"]) * r["rate"] * 1.5
                r["total"] = round(r["total"] + late_fee, 2)
                print("Late fee added:", late_fee)
            r["status"] = "Returned"

            items = load_equipment()
            item = find_equipment(items, r["equipment_id"])
            if item is not None:
                item["quantity"] += 1
                save_equipment(items)
            save_data(FILE_NAME, rentals)
            update_invoice(r)
            print("Equipment returned! Final Total:", r["total"])
            return
    print("ID not found.")


def update_invoice(rental):
    """Keep the invoice correct if a late fee was added."""
    payments = load_data("payments.json")
    for p in payments:
        if p["rental_id"] == str(rental["id"]):
            p["total_cost"] = rental["total"]
            p["remaining_amount"] = round(rental["total"] - p["amount_paid"], 2)
            if p["remaining_amount"] > 0:
                p["payment_status"] = "Partially Paid" if p["amount_paid"] else "Unpaid"
            save_data("payments.json", payments)


def total_revenue():
    total = sum(r["total"] for r in load_data(FILE_NAME))
    print("Total Revenue:", round(total, 2), "EGP")


def rental_menu():
    while True:
        print("\nRental Management")
        print("1. Create Rental")
        print("2. View Rentals")
        print("3. Return Equipment")
        print("4. Calculate Rental Cost")
        print("5. View Inventory")
        print("6. Total Revenue")
        print("7. Back")

        choice = input("Choose: ").strip()

        if choice == "1":
            create_rental()
        elif choice == "2":
            view_rentals()
        elif choice == "3":
            return_equipment()
        elif choice == "4":
            rate = read_number("Daily rate: ", float, 1)
            days = read_number("Days: ", int, 1)
            print("Total Cost:", calculate_rental_cost(rate, days))
        elif choice == "5":
            view_inventory()
        elif choice == "6":
            total_revenue()
        elif choice == "7":
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    rental_menu()





