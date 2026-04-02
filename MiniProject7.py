# Bank account system
account = {}

# 1. Create account
def create_account():
    name = input("Enter account holder name: ")
    balance = float(input("Enter initial balance: "))
    account["name"] = name
    account["balance"] = balance
    print("Account created successfully")

# 2. Deposit
def deposit():
    amount = float(input("Enter amount to deposit: "))
    account["balance"] += amount
    print("Amount deposited")

# 3. Withdraw
def withdraw():
    amount = float(input("Enter amount to withdraw: "))
    if amount <= account["balance"]:
        account["balance"] -= amount
        print("Amount withdrawn")
    else:
        print("Insufficient balance")

# 4. Check Balance
def check_balance():
    print("Account Holder:", account["name"])
    print("Current Balance:", account["balance"])

# Menu-driven program
def main():
    while True:
        print("\n1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            create_account()
        elif choice == 2:
            deposit()
        elif choice == 3:
            withdraw()
        elif choice == 4:
            check_balance()
        elif choice == 5:
            print("Thank you for using the bank system")
            break
        else:
            print("Invalid choice")

main()