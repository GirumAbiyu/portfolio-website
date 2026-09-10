# This program simulates a mini ATM
# @author Girum Abiyu

def main ():
    balance = 1500
    choice = ""
    
    while choice.lower() != 'e':
        choice = get_menu_choice()
        
        if choice == 'W':
            balance = process_withdrawal(balance) 
        elif choice == 'D':
            balance = process_deposit(balance)
        elif choice == 'B':
            print(f"Current balance: ${balance:,.2f}")

        print()
    print("Thank you for banking with us.")

# getMenuChoice presents a banking menu of choices
# @return The customer's menu choice as a single upper
#         case letter.
def get_menu_choice():
    print("=" * 20)
    print("Enter W for Withdraw")
    print("Enter D for Deposit")
    print("Enter B for Balance")
    print("Enter E for Exit")
    print("=" * 20)
    
    return input("Choice: ").upper()

# processWithdrawal processes a customer's withdrawal
# @param balance The current balance
# @return The updated balance
def process_withdrawal(balance):
    # Get amount to withdraw
    amount_to_withdraw = float(input("Enter withdrawl amount: $"))
    
    # Validate withdraw amount
    if amount_to_withdraw <= 0:
        print("Improper withdraw amount entered.")
    elif amount_to_withdraw > balance:
        print("Insufficient funds.")
    else:
        balance -= amount_to_withdraw
        print(f"Please take your ${amount_to_withdraw:,.2f}")
    return balance

# processDeposit processes a customer's deposit
# @param balance The current balance
# @return The updated balance
def process_deposit(balance):
    # Get amount to deposit
    amount_to_deposit = float(input("Enter deposit amount: $"))
    
    # Validate deposit amount
    if amount_to_deposit <= 0:
        print("Improper deposit amount entered.")
    else:
        balance += amount_to_deposit
        print(f"${amount_to_deposit:,.2f} deposited.")
    return balance

main()