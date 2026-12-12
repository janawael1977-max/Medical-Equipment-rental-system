# Rental Management 

rentals = []
inventory = {"Camera": 3, "Tripod": 5, "Drone": 2, "Microphone": 4}

def calculate_rental_cost(daily_rate, days):
    total = daily_rate * days
    if days >= 7:
        total = total * 0.9  # خصم 10% لو 7 أيام أو أكتر
    return total

def view_inventory():
    print("\nAvailable Equipment:")
    for eq, qty in inventory.items():
        print(eq, ":", qty)

def create_rental():
    view_inventory()
    rental_id = len(rentals) + 1
    customer = input("customer name:  ")
    equipment = input("Equipment name:  ")

    if equipment not in inventory or inventory[equipment] <= 0:
        print("Equipment not available!")
        return

    rate = float(input("Daily rate:  "))
    days = int(input("days:  "))

    total = calculate_rental_cost(rate, days)
    inventory[equipment] -= 1

    rentals.append({
        "id": rental_id,
        "customer": customer,
        "equipment": equipment,
        "rate": rate,
        "days": days,
        "total": total, 
        "status": "Active"
    })
    print("Rental created! ID:", rental_id, "| Total:", total) 

def view_rentals():
    if len(rentals) == 0:
        print("No rentals yet.")
        return

    for item in rentals:
        print(item["id"], "-", item["customer"], "-", item["equipment"], "-", item["status"])

def return_equipment():
    target_id = int(input("Enter Rental ID: "))
    for item in rentals:
        if item["id"] == target_id:
            if item["status"] == "Returned":
                print("Already returned!")
                return

            actual_days = int(input("Actual days used: "))
            if actual_days > item["days"]:
                extra_days = actual_days - item["days"]
                late_fee = extra_days * item["rate"] * 1.5
                item["total"] += late_fee
                print("Late fee added:", late_fee)

            item["status"] = "Returned"
            inventory[item["equipment"]] += 1
            print("Equipment returned! Final Total:", item["total"])
            return
    print("ID not found.")

def total_revenue():
    total = 0
    for item in rentals:
        total += item["total"]
    print("Total Revenue:", total)

def rental_menu():
    while True:
        print("\nRental Management")
        print("1. Create Rental")
        print("2. View Rentals")
        print("3. Return Equipment")
        print("4. Calculate Rental Cost")
        print("5. View Inventory")
        print("6. Total Revenue")
        print("7. Exit")

        choice = input("Choose: ")

        if choice == "1":
            create_rental()
        elif choice == "2":
            view_rentals()
        elif choice == "3":
            return_equipment()
        elif choice == "4":
            r = float(input("Daily rate: "))
            d = int(input("Days: "))
            print("Total Cost:", calculate_rental_cost(r, d))
        elif choice == "5":
            view_inventory()
        elif choice == "6":
            total_revenue()
        elif choice == "7":
            break

rental_menu()

