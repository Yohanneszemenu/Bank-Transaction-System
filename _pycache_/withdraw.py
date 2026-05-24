from data import accounts
from datetime import datetime

def withdraw_money(acc_no):
    print("\nSelect Account Type:")
    print("1. Checking")
    print("2. Saving")
    print("3. Debit")
    input("Choice: ")  # Just for realism

    print("\nWithdrawal Options:")
    options = [100, 200, 500, 1000, 2000, 3000, 4000]
    for i, amt in enumerate(options, 1):
        print(f"{i}. {amt}")
    print("8. Other")

    choice = int(input("Select option: "))

    if choice == 8:
        amount = int(input("Enter withdrawal amount: "))
    else:
        amount = options[choice - 1]

    if amount > 5000:
        print("Maximum withdrawal per transaction is 5000 Birr.")
        return

    if accounts[acc_no]["daily_withdrawn"] + amount > 10000:
        print("Daily withdrawal limit exceeded (10,000 Birr).")
        return

    if amount > accounts[acc_no]["balance"]:
        print("Insufficient balance.")
        return

    accounts[acc_no]["balance"] -= amount
    accounts[acc_no]["daily_withdrawn"] += amount

    receipt = input("Do you want a receipt? (yes/no): ").lower()
    if receipt == "yes":
        print("\n--- Withdrawal Receipt ---")
        print("Commercial Bank of Ethiopia")
        print(f"Account: {acc_no}")
        print(f"Withdrawn: {amount} Birr")
        print(f"Date & Time: {datetime.now()}")
        print("--------------------------")

    print("Please take your cash.")
    print("Withdrawal successful.")