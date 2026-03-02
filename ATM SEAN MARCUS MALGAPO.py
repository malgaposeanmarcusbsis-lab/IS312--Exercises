malgapobalance = 0 
malgapoloop = True

print("--- Welcome to MALGAPO's ATM ---")

while malgapoloop:
    print("\n1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    
    choice = input("Select an option (1-4): ")

    if choice == '1':
        print(f"Current Balance: ${malgapobalance:.2f}")

    elif choice == '2':
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            malgapobalance += amount
            print(f"${amount:.2f} deposited successfully.")
        else:
            print("Invalid amount.")

    elif choice == '3':
        amount = float(input("Enter withdrawal amount: "))
        if amount > malgapobalance:
            print("Insufficient funds!")
        elif amount <= 0:
            print("Invalid amount.")
        else:
            malgapobalance -= amount
            print(f"${amount:.2f} withdrawn successfully.")

    elif choice == '4':
        print("Thank you for using the MALGAPO's ATM. Goodbye!")
        malgapoloop = False 

    else:
        print("Invalid selection. Please try again.")