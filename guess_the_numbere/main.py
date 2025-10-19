import random
LOWEST_NUM = 1
HIGHEST_NUM = 100

answer = random.randint(LOWEST_NUM, HIGHEST_NUM)

guesses = 0
is_running = True


print("*******Guess the number*********")
print(f"Guess the number between {LOWEST_NUM} and {HIGHEST_NUM}.")

while is_running:
    user_input = input("Enter your number: ")
    
    if user_input.isdigit():
        guesses += 1
        user_input = int(user_input)

        if user_input < LOWEST_NUM or user_input > HIGHEST_NUM:
            print("That number is out of range")
            print(f"Please guess the number between {LOWEST_NUM} and {HIGHEST_NUM}.")
        elif user_input < answer:
            print("Your guess is low!!")
        elif user_input > answer:
            print("Your guess is high!!")
        else:
            print(f"CORRECT!! The answer was {answer}")
            print(f"Number of guesses you take: {guesses}")
            is_running = False
        
    else:
        print("Invalid guess")
        print(f"Please guess the number between {LOWEST_NUM} and {HIGHEST_NUM}.")


