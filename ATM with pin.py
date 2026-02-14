# ATM Transaction Simulation with Login & PIN Authentication

accounts = {
    "vipul": {"pin": "1234", "balance": 1000.0},
    "darshan": {"pin": "4321", "balance": 1500.0},
    "Krushnal": {"pin": "9988", "balance": 500.0}
}

print("------ Welcome to Python ATM ------")

username = input("Enter Username: ")

if username not in accounts:
    print("User not found! Try Again")
    exit()

attempts = 3
while attempts > 0:
    pin = input("Enter 4-digit PIN: ")

    if pin == accounts[username]["pin"]:
        print("Login Successful!\n")
        break
    else:
        attempts -= 1
        print(f"Incorrect PIN. Attempts left: {attempts}")

if attempts == 0:
    print("Too many failed attempts. Account locked.")
    exit()

# ATM Menu
while True:
    print("\n------ ATM MENU ------")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Enter numbers only.")
        continue

    if choice == 1:
        try:
            amount = float(input("Enter Deposit Amount: "))
            if amount <= 0:
                print("Invalid amount. Must be positive.")
                continue
            accounts[username]["balance"] += amount
            print("Amount deposited successfully.")
        except ValueError:
            print("Invalid amount.")

    elif choice == 2:
        try:
            amount = float(input("Enter Withdrawal Amount: "))
            if amount <= 0:
                print("Invalid amount.")
                continue
            if amount > accounts[username]["balance"]:
                print("Insufficient balance.")
                continue
            accounts[username]["balance"] -= amount
            print("Withdrawal successful.")
        except ValueError:
            print("Invalid amount.")

    elif choice == 3:
        print("Current Balance:", accounts[username]["balance"])

    elif choice == 4:
        print("Thank you for using the ATM.")
        break

    else:
        print("Invalid choice. Select 1-4 only.")
