import json
import os
from datetime import datetime
from database import load_data as rental_data

FILE_NAME = "payments.json"


def load_data():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []

    except (json.JSONDecodeError, IOError):
        print("Error loading payment data!")
        return []


def save_data(data):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True

    except (IOError, TypeError):
        print("Error saving payment data!")
        return False


def generate_payment_id(data):
    numbers = []

    for record in data:
        payment_id = record.get("payment_id", "")

        if payment_id.startswith("PAY"):
            try:
                numbers.append(int(payment_id[3:]))
            except ValueError:
                continue

    new_number = max(numbers, default=0) + 1
    return f"PAY{new_number:03d}"


def add_payment():
    data = load_data()

    try:
        rental_id = input("Enter Rental ID: ").strip()

        rental = None
        for r in rental_data("rentals.json"):
            if str(r["id"]) == rental_id:
                rental = r

        if rental is None:
            print("Rental not found!")
            return

        if any(p["rental_id"] == rental_id for p in data):
            print("This rental already has a payment. Use Update Payment.")
            return

        customer_name = rental["customer"]
        total_cost = rental["total"]
        print("Customer:", customer_name, "| Total Cost:", total_cost)

        amount_paid = float(input("Enter Amount Paid: "))

        if total_cost <= 0 or amount_paid < 0:
            print("Invalid amount!")
            return

        if amount_paid > total_cost:
            print("Amount paid cannot exceed total cost!")
            return

        remaining_amount = round(total_cost - amount_paid, 2)

        if remaining_amount == 0:
            status = "Paid"
        elif amount_paid == 0:
            status = "Unpaid"
        else:
            status = "Partially Paid"

        payment_date = datetime.now().strftime("%Y-%m-%d")

        payment = {
            "payment_id": generate_payment_id(data),
            "rental_id": rental_id,
            "customer_name": customer_name,
            "total_cost": total_cost,
            "amount_paid": amount_paid,
            "remaining_amount": remaining_amount,
            "payment_date": payment_date,
            "payment_status": status
        }

        data.append(payment)

        if save_data(data):
            print("\nPayment recorded successfully!")
            print("Payment ID:", payment["payment_id"])

    except ValueError:
        print("Please enter valid numeric amounts!")


def view_payments():
    data = load_data()

    if not data:
        print("No payment records found.")
        return

    for payment in data:
        print("\n-----------------------------")

        for key, value in payment.items():
            print(f"{key}: {value}")

        print("-----------------------------")


def search_payment():
    data = load_data()

    payment_id = input("Enter Payment ID: ").strip()

    for payment in data:
        if payment.get("payment_id") == payment_id:
            print("\nInvoice Found:")

            for key, value in payment.items():
                print(f"{key}: {value}")

            return

    print("Payment record not found.")


def update_payment():
    data = load_data()

    payment_id = input("Enter Payment ID: ").strip()

    for payment in data:
        if payment.get("payment_id") == payment_id:

            try:
                new_amount = float(
                    input("Enter New Total Amount Paid: ")
                )

                if new_amount < 0 or new_amount > payment["total_cost"]:
                    print("Invalid payment amount!")
                    return

                payment["amount_paid"] = new_amount

                payment["remaining_amount"] = round(
                    payment["total_cost"] - new_amount, 2
                )

                if payment["remaining_amount"] == 0:
                    payment["payment_status"] = "Paid"

                elif new_amount == 0:
                    payment["payment_status"] = "Unpaid"

                else:
                    payment["payment_status"] = "Partially Paid"

                if save_data(data):
                    print("Payment updated successfully!")

                return

            except ValueError:
                print("Please enter a valid amount!")
                return

    print("Payment record not found.")


def generate_invoice():
    data = load_data()

    payment_id = input("Enter Payment ID: ").strip()

    for payment in data:
        if payment.get("payment_id") == payment_id:

            print("\n========== INVOICE ==========")
            print("Payment ID:", payment["payment_id"])
            print("Rental ID:", payment["rental_id"])
            print("Customer Name:", payment["customer_name"])
            print("Payment Date:", payment["payment_date"])
            print("-----------------------------")
            print("Total Cost:", payment["total_cost"], "EGP")
            print("Amount Paid:", payment["amount_paid"], "EGP")
            print("Remaining:", payment["remaining_amount"], "EGP")
            print("Payment Status:", payment["payment_status"])
            print("=============================")

            return

    print("Invoice not found.")


def payment_menu():
    while True:
        print("\n===== Payment & Billing Management =====")
        print("1. Add Payment")
        print("2. View Payments")
        print("3. Search Payment")
        print("4. Update Payment")
        print("5. Generate Invoice")
        print("6. Back")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_payment()

            elif choice == 2:
                view_payments()

            elif choice == 3:
                search_payment()

            elif choice == 4:
                update_payment()

            elif choice == 5:
                generate_invoice()

            elif choice == 6:
                break

            else:
                print("Invalid choice! Choose from 1 to 6.")

        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    payment_menu()



