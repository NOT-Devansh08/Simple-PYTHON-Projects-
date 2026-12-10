# Immutable account details stored in Tuples 
account_holder = ("DEVANSH GUPTA", "8168822618")  # (Name, Account Number)
correct_pin = 2013
balance = 8920130

# Empty list to store transaction details
transactions = []

print("=== WELCOME TO YOUR TRUSTED ATM ===")
entered_pin = int(input("Enter your 4-digit PIN: "))

if entered_pin == correct_pin:
    print("\nLogin Successful!")
    print("Account Holder:", account_holder[0].upper())
    print("Account Number:", account_holder[1])
    
    print("\n1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money (with Fast Cash check)")
    
    choice = int(input("Select an option (1-3): "))
    
    if choice == 1:
        transactions.append("Checked Balance")
        print("Available Balance: Rs.", balance)
        
    elif choice == 2:
        amount = int(input("Enter deposit amount: Rs. "))
        if amount > 0:
            balance += amount
            transactions.append("Deposited Rs. " + str(amount))
            print("Amount deposited successfully.")
        else:
            print("Invalid deposit amount.")
            
    elif choice == 3:
        amount = int(input("Enter withdrawal amount: Rs. "))
        # Nested conditions for multiple ATM rules
        if amount <= 0:
            print("Invalid amount entered.")
        elif amount > 5000000:
            print("Limit exceeded! Maximum withdrawal per transaction is Rs. 50,00,000.")
        elif amount > balance:
            print("Insufficient funds in your account.")
        else:
            balance -= amount
            transactions.append("Withdrew Rs. " + str(amount))
            print("Please collect your cash: Rs.", amount)
    else:
        print("Invalid menu choice.")
        
    # Mini-Receipt Output
    print("\n--- MINI RECEIPT ---")
    print("Updated Balance: Rs.", balance)
    print("Session Activity:", transactions)
    print("--------------------")
else:
    print("Access Denied! Incorrect PIN.")
