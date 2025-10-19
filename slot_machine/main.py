# Python slot machine

import random

def deposit():
    amount = float(input("Enter the amount that you want to deposit ₹"))
    if amount <= 0:
        print("Amount should be greater than 0.")
        return 0
    if amount > 0:
        print(f"₹{amount} successfully added in your account.")
        return amount
    

def spin_row():
    symbols = ['🍔', '🍕', '🥞', '🥪', '🍞', '🥗', '🍩', '🍪', '🍫']
    response = []
    for _ in range(3):
        response.append(random.choice(symbols))
    return response


def print_row(response):
    print(" | ".join(response))

def winning_amount(response, bet):
    if response[0] == response[1] == response[2]:
        if response[0] == "🍔":
            return bet * 2
        elif response[0] == "🍕":
            return bet * 3
        elif response[0] == "🥞":
            return bet * 4
        elif response[0] == "🥪":
            return bet * 5
        elif response[0] == "🍞":
            return bet * 6
        elif response[0] == "🥗":
            return bet * 7
        elif response[0] == "🍩":
            return bet * 8
        elif response[0] == "🍪":
            return bet * 9
        elif response[0] == "🍫":
            return bet * 10

    else:
            return 0

def main():
    balance = 0 
    print("****************")
    print("Welcome to slot machine")
    print("Symbols: 🍔 🍕 🥞 🥪 🍞 🥗 🍩 🍪 🍫")
    print("****************")

    balance += deposit()
    print(f"Your current balance is ₹{balance}")

    while True:
        choice = input("Press enter to play & (q for quit): ")

        if choice == 'q':
            break
        
        if balance == 0:
            break

        bet = input("Enter the bet amount ₹")

        if not bet.isdigit():
            print("Please enter a valid number")
            continue

        bet = float(bet)

        if bet > balance:
            print("Insufficient amount.")
            continue
        elif bet <= 0:
            print("Please give your bet greater than zero.")
            continue
        
        balance -= bet 
        print(f"Your current balance is ₹{balance}")

        response = spin_row()
        print("Spinning...\n")

        print_row(response)   

        payout = winning_amount(response, bet)
        balance += payout
        if payout > 0:
            print(f"Yay! you won ₹{payout}")
            print()
            print(f"Now, your balance is ₹{balance}")
        else: 
            print("Sorry you loose this bet.")
    
    print(f"Game Over! You left with {balance}")



if __name__ == '__main__':
    main()