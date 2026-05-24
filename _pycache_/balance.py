from data import accounts

def check_balance(acc_no):
    print(f"\nYour current balance is: {accounts[acc_no]['balance']} Birr")