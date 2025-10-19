# Banking app



def show_balance(BALANCE):
    print("******************")
    print(f"Your current balance is ₹{BALANCE}")
    print("******************")

def deposit():
    print("*********Deposit Section**********")
    amount = float(input("Enter the amount that you want to deposit ₹"))
    
    if amount > 0: 
        print(f"₹{amount} successfully deposited to your account.")
        return amount
        
    else:
        print("Amount should be greater than zero.")
        return 0

def withdraw(BALANCE):
    print("*********Withdraw Section**********")
    withdraw_amount = float(input("Enter the amount that you want to withdraw ₹"))

    if (withdraw_amount > 0) and (BALANCE >= withdraw_amount):
        print(f"₹{withdraw_amount} successfully withdraw from your account.")
        return withdraw_amount
    elif (BALANCE < withdraw_amount):
        print("Balance should be greater or equal to withdraw amount")
    else:
        print("Amount should be greater than zero.")
        return 0



def main():
    BALANCE = 0
    while True:
        print("\n ********Yash Bank*******")
        print()
        print("*******************")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("*******************")

        choice = input("Enter your choice: ")

        match choice:
            case '1':
                show_balance(BALANCE)
            case '2':
                BALANCE += deposit()
                print(f"Your current balance is ₹{BALANCE}")
            case '3':
                BALANCE -= withdraw(BALANCE)
                print(f"Your current balance is ₹{BALANCE}")
            case '4':
                break 
            case _:
                print("Invalid choice")
    print("Thank you!! Have a nice day.")


if __name__ == "__main__":
    main()