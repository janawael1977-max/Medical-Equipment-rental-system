"""
customers.py
Member 3 - Customer Management
Medical Equipment & Home Care Rental System

كل عميل بيتخزن في شكل dictionary:
    {"id": 1, "name": "...", "phone": "...", "address": "..."}
وكل العملاء في list واحدة، بتتحفظ في ملف customers.json
"""

import json
import os
from database import load_data

CUSTOMERS_FILE = "customers.json"


# ---------- تخزين ----------

def _load_customers():
    """تقرأ العملاء من الملف. لو الملف مش موجود ترجع list فاضية."""
    if not os.path.exists(CUSTOMERS_FILE):
        return []
    try:
        with open(CUSTOMERS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            return []
        return data
    except (json.JSONDecodeError, OSError):
        return []


def _save_customers(customers):
    """تحفظ الـ list في الملف."""
    try:
        with open(CUSTOMERS_FILE, "w", encoding="utf-8") as f:
            json.dump(customers, f, ensure_ascii=False, indent=4)
        return True
    except OSError as e:
        print(f"مشكلة في حفظ الملف: {e}")
        return False


def _next_id(customers):
    """أول رقم فاضي بعد أكبر id موجود."""
    if not customers:
        return 1
    return max(c["id"] for c in customers) + 1


# ---------- إضافة ----------

def add_customer(name, phone, address):
    """تضيف عميل جديد. بترجع الـ id، أو None لو فيه مشكلة."""
    name = str(name).strip()
    phone = str(phone).strip()
    address = str(address).strip()

    if not name:
        print("اسم العميل مطلوب.")
        return None
    if not phone.isdigit() or len(phone) < 8:
        print("رقم التليفون لازم يكون أرقام بس، 8 أرقام على الأقل.")
        return None

    customers = _load_customers()

    for c in customers:
        if c.get("phone") == phone:
            print("فيه عميل مسجل بنفس الرقم.")
            return None

    customer = {
        "id": _next_id(customers),
        "name": name,
        "phone": phone,
        "address": address,
    }
    customers.append(customer)

    if not _save_customers(customers):
        return None
    return customer["id"]


# ---------- عرض ----------

def list_customers():
    """ترجع كل العملاء."""
    return _load_customers()


def print_customers():
    """تطبع كل العملاء في جدول بسيط."""
    customers = _load_customers()
    if not customers:
        print("مفيش عملاء مسجلين.")
        return

    print(f"{'ID':<5}{'NAME':<25}{'PHONE':<15}{'ADDRESS'}")
    print("-" * 70)
    for c in customers:
        print(f"{c['id']:<5}{c['name']:<25}{c['phone']:<15}{c['address']}")


# ---------- بحث ----------

def search_customer(keyword):
    """بتبحث بالاسم أو الرقم. بترجع list بالنتايج."""
    keyword = str(keyword).strip().lower()
    if not keyword:
        return []

    results = []
    for c in _load_customers():
        if keyword in c["name"].lower() or keyword in c["phone"]:
            results.append(c)
    return results


# ---------- تعديل ----------

def update_customer(customer_id, name=None, phone=None, address=None):
    """بتعدل بيانات عميل. اللي مش هتبعته بيفضل زي ما هو."""
    customers = _load_customers()

    for c in customers:
        if c["id"] == customer_id:
            if name is not None:
                name = str(name).strip()
                if not name:
                    print("الاسم مينفعش يبقى فاضي.")
                    return False
                c["name"] = name

            if phone is not None:
                phone = str(phone).strip()
                if not phone.isdigit() or len(phone) < 8:
                    print("رقم التليفون مش صحيح.")
                    return False
                for other in customers:
                    if other["id"] != customer_id and other["phone"] == phone:
                        print("الرقم ده مستخدم مع عميل تاني.")
                        return False
                c["phone"] = phone

            if address is not None:
                c["address"] = str(address).strip()

            return _save_customers(customers)

    print("مفيش عميل بالرقم ده.")
    return False


# ---------- حذف ----------

def delete_customer(customer_id):
    """بتحذف عميل. بترجع True لو اتحذف."""
    customers = _load_customers()
    remaining = [c for c in customers if c["id"] != customer_id]

    if len(remaining) == len(customers):
        print("مفيش عميل بالرقم ده.")
        return False

    return _save_customers(remaining)


# ---------- القائمة ----------

def customers_menu():
    while True:
        print("\nCustomer Management")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Back")
        choice = input("Choose: ").strip()

        if choice == "1":
            new_id = add_customer(input("Name: "), input("Phone: "), input("Address: "))
            if new_id:
                print("Customer added! ID:", new_id)
        elif choice == "2":
            print_customers()
        elif choice == "3":
            results = search_customer(input("Name or phone: "))
            for c in results:
                print(c["id"], "-", c["name"], "-", c["phone"], "-", c["address"])
            if not results:
                print("No results.")
        elif choice in ("4", "5"):
            text = input("Customer ID: ").strip()
            if not text.isdecimal():
                print("Invalid ID!")
            elif choice == "4":
                print("Leave empty to keep the old value.")
                name = input("New name: ").strip() or None
                phone = input("New phone: ").strip() or None
                address = input("New address: ").strip() or None
                if update_customer(int(text), name, phone, address):
                    print("Customer updated!")
            elif any(r["customer_id"] == int(text) and r["status"] == "Active"
                     for r in load_data("rentals.json")):
                print("Cannot delete: this customer has an active rental.")
            elif delete_customer(int(text)):
                print("Customer deleted!")
        elif choice == "6":
            break
        else:
            print("Invalid choice!")


# ---------- تجربة سريعة ----------

if __name__ == "__main__":
    customers_menu()




