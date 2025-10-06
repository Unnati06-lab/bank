# Bank Account Balance Program

# Ask user for initial balance and deposit amount
initial_balance = float(input("Enter initial balance: ₹"))
deposit = float(input("Enter deposit amount: ₹"))

# Calculate new balance after deposit
new_balance = initial_balance + deposit

# Display results
print("\nInitial Balance: ₹", initial_balance)
print("Deposit: ₹", deposit)
print("New Balance after deposit: ₹", new_balance)