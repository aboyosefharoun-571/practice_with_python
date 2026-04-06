"""
Central Bank System

backend for ATM
"""

bank_db = {
    "1001": {"name": "Ahmed", "pin": "1234", "balance": 1500, "history": []},
    "1002": {"name": "Fatima", "pin": "0000", "balance": 3000, "history": []},
    "1003": {"name": "Ali", "pin": "9876", "balance": 50, "history": []}
}

# 1. Login 
def login(account_num, pin):

    user = bank_db.get(account_num)

    if user and user.get('pin') == pin:
        print(f"Hello, {user.get('name')}")
        return True
    return False

# 2. Deposit
def deposit(account_num):
    try:
        amount_input = input("Enter amount to add: ")
        amount = float(amount_input)
        if amount > 0:
            bank_db[account_num]['balance'] += amount
            bank_db[account_num]['history'].append(f"Deposit: {amount}")
            print("Success")
        else:
            print("failed")

    except ValueError:
        print("Error: Enter a vaild number!")

def main():
    while True:
        account_num = input("Enter Account Number: ")
        pin = input("Enter Password: ")

        result = login(account_num, pin)
        if result:
            while True:
                choice = input("Enter 1, 2, 3, 4, : ")
                if choice == '1':
                    deposit(account_num)
                elif choice == '2':
                    print("no ")
                    return # Exist a program
                else:
                    print("xxx")
        else:
            print("Error: Enter a Vaild Account or password")

if __name__ == "__main__":
    main()