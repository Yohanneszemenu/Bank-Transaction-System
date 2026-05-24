from data import accounts

def authenticate():
    acc_no = input("Enter Account Number: ")

    if acc_no not in accounts:
        print("Account not found.")
        return None

    attempts = 3
    while attempts > 0:
        pin = input("Enter PIN: ")
        if accounts[acc_no]["pin"] == pin:
            print("Authentication successful.")
            return acc_no
        else:
            attempts -= 1
            print(f"Incorrect PIN. Attempts remaining: {attempts}")

    print("Too many incorrect attempts. Account temporarily locked.")
    return None