from auth import authenticate
from balance import check_balance
from deposit import deposit_money
from withdraw import withdraw_money

def atm_system():
    acc_no = authenticate()
    if acc_no is None:
        return

    while True:
        print("\n=== ATM Menu ===")
        print("1. Balance Inquiry")
        print("2. Deposit")
        print("3. Withdrawal")
        print("4. Exit")

        choice = input("Select option: ")

        if choice == "1":
            check_balance(acc_no)
        elif choice == "2":
            deposit_money(acc_no)
        elif choice == "3":
            withdraw_money(acc_no)
        elif choice == "4":
            print("Thank you for using our ATM.")
            break
        else:
            print("Invalid option.")