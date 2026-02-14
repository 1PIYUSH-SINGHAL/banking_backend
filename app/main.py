from app.services import createAccount, deposit, withdraw, get_account

def menu():
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. View Account")
    print("5. Exit")

def main():
    while True:
        menu()
        choice = input("Choose option: ")

        if choice == "1":
            name = input("Enter name: ")
            balance = float(input("Initial balance: "))
            acc = createAccount(name, balance)
            print(f"Account created with ID {acc.id}")

        elif choice == "2":
            acc_id = int(input("Account ID: "))
            amount = float(input("Amount: "))
            acc = deposit(acc_id, amount)
            if acc:
                print("Deposit successful")
            else:
                print("Account not found")

        elif choice == "3":
            acc_id = int(input("Account ID: "))
            amount = float(input("Amount: "))
            try:
                acc = withdraw(acc_id, amount)
                if acc:
                    print("Withdrawal successful")
                else:
                    print("Account not found")
            except ValueError as e:
                print(e)

        elif choice == "4":
            acc_id = int(input("Account ID: "))
            acc = get_account(acc_id)
            if acc:
                print(f"Name: {acc.name}, Balance: {acc.balance}")
            else:
                print("Account not found")

        elif choice == "5":
            break

if __name__ == "__main__":
    main()