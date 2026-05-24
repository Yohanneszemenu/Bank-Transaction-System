# view_accounts.py
import data

def show_registered_accounts():
    print("\n=== Registered Bank Accounts ===")

    if not data.accounts:
        print("No accounts have been registered yet.")
        return

    for acc_no, info in data.accounts.items():
        print("\n---------------------------")
        print("Account Number:", acc_no)
        print("Name:", info["name"])
        print("Phone:", info["phone"])
        print("Balance:", info["balance"], "Birr")