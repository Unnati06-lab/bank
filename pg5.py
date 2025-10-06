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
# Bank Account Balance Program with Withdraw Feature

# Ask user for initial balance and deposit amount
initial_balance = float(input("Enter initial balance: ₹"))
deposit = float(input("Enter deposit amount: ₹"))

# Calculate new balance after deposit
new_balance = initial_balance + deposit

# Display results
print("\nInitial Balance: ₹", initial_balance)
print("Deposit: ₹", deposit)
print("New Balance after deposit: ₹", new_balance)

# Withdraw feature
withdraw = float(input("Enter withdrawal amount: ₹"))
final_balance = new_balance - withdraw

# Display final balance
print("Withdraw: ₹", withdraw)
print("Final Balance: ₹", final_balance)
# Program to calculate electricity bill based on units consumed and apply discount if bill exceeds Rs 1000

units = float(input("Enter number of units consumed: "))
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)

if bill > 1000:
    discount = bill * 0.10
    bill -= discount
    print(f"10% discount applied: ₹{discount:.2f}")

print(f"Total electricity bill: ₹{bill:.2f}")