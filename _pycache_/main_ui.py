# main_ui.py
import account_creation_module
import view_accounts
import atm_interface   # for accessing an account later

def main():
    while True:
        print("\n=== Welcome to the Commercial Bank of Ethiopia ===")
        print("1. Create an Account")
        print("2. Access an Account")
        print("3. View Registered Accounts")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            account_creation_module.create_account()

        elif choice == "2":
            atm_interface.atm_system()

        elif choice == "3":
            view_accounts.show_registered_accounts()

        elif choice == "4":
            print("Thank you for banking with us. Have a great day!")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()