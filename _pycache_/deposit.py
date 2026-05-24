from data import accounts
from datetime import datetime

def deposit_money(acc_no):
    amount = int(input("Enter amount to deposit: "))
    print("Please insert the cash into the deposit box...")

    accounts[acc_no]["balance"] += amount

    receipt = input("Do you want a receipt? (yes/no): ").lower()
    if receipt == "yes":
        print("\n--- Deposit Receipt ---")
        print("Commercial Bank of Ethiopia")
        print(f"Account: {acc_no}")
        print(f"Deposited: {amount} Birr")
        print(f"Date & Time: {datetime.now()}")
        print("-----------------------")

    print("Deposit successful.")