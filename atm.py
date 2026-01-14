balance = 10000.00
correct_pin = "2026"
attempts = 3

while attempts > 0:
    pin = input("Enter your pin: ")
    if pin == correct_pin:
        print("Pin accepted.")
        break
    else:
        attempts -= 1
        print("Incorrect Pin. Attempts left:", attempts)
if attempts == 0:
    print("Card blocked try agin later!")
    exit ( )

pin = input("Enter you pin: ")
if pin != correct_pin:
    print("Incorrect pin.Access denied")
    exit( )

while True:
    print("\n---Welcome to the ATM---")
    print("1.Check balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")
    choice = input("Choose an option(1-4): ")   
    if choice == "1":
        print("Your balance is: ",balance)
    elif choice == "2":
        amount =float(input("Enter amount you want to deposit: "))
        if amount <= 0:
            print("Invalid deposit amount.")
        else:
            balance += amount
            print("Deposit successful. New balance: ",balance)
    elif choice == "3":
        amount = float(input("Enter amount to withdraw: "))
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Withdrawal successful. New balance: ",balance)
    elif choice == "4":
        print("Thank You for using the ATM...")
        break
    else:
        print("Invalid option.")
    print( )