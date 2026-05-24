# account_creation_module.py
import random
import data

def generate_account_number():
    prefix = random.choice(["1000", "10000", "100000"])
    remaining_digits = 13 - len(prefix)
    return prefix + "".join(str(random.randint(0, 9)) for _ in range(remaining_digits))

def create_pin():
    while True:
        pin = input("Create a 4-digit ATM PIN: ")
        confirm_pin = input("Confirm your PIN: ")

        if not pin.isdigit() or len(pin) != 4:
            print("❌ PIN must be exactly 4 digits.")
        elif pin != confirm_pin:
            print("❌ PINs do not match. Try again.")
        else:
            return pin

def create_account():
    print("\n=== Account Creation ===")

    name = input("Full Name: ")
    age = input("Age: ")
    gender = input("Gender: ")
    email = input("Email: ")
    phone = input("Phone Number: ")

    has_id = input("Do you have an official citizenship ID? (yes/no): ").lower()

    if has_id != "yes":
        print("\nSorry, we cannot proceed due to bank policy against fraudulent activities.")
        return

    address = input("Address: ")
    subcity = input("Subcity where ID was issued: ")
    issue_date = input("ID Issue Date: ")
    expiry_date = input("ID Expiry Date: ")

    account_number = generate_account_number()

    print("\n🔐 Set up your ATM PIN")
    pin = create_pin()

    data.accounts[account_number] = {
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "id_info": {
            "address": address,
            "subcity": subcity,
            "issue_date": issue_date,
            "expiry_date": expiry_date
        },
        "balance": 0,
        "pin": pin
    }

    print("\n✅ Account created successfully!")
    print("Your Account Number:", account_number)
    print("Please keep your PIN confidential.")
    