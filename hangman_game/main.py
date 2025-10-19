import random

words = ('apple', 'orange', 'papaya', 'banana', 'guava', 'pineapple', 'mango', 'cherry')

hangman_art = {
    0: (" ",
        " ",
        " " ),
    1: (" o ",
        "   ",
        "   " ),
    2: (" o ",
        " | ",
        "   " ),
    3: (" o ",
        "/| ",
        "   " ),
    4: (" o ",
        "/|\\",
        "   " ),
    5: (" o ",
        "/|\\",
        "/   " ),
    6: (" o ",
        "/|\\",
        "/ \\  " )
}

def display_man(wrong_guess):
    for line in hangman_art[wrong_guess]:
        print(line)

def display_hint(user_answer):
    print(" ".join(user_answer))

def display_answer(answer):
    print("Answer: " + answer)

def main():
    print("*****************")
    print("****HANGMAN GAME*****")
    print("*****************")
    
    wrong_guess = 0
    max_wrong_guesses = 6
    
    answer = random.choice(words)
    user_answer = ['_'] * len(answer)
    guessed_letters = set()  # Track guessed letters
    
    while wrong_guess < max_wrong_guesses:
        display_hint(user_answer)
        
        user_guess = input("\nEnter your guess: ").lower()
        
        if user_guess.isdigit():
            print("Please enter a letter, not a number.")
            continue
        
        if user_guess in guessed_letters:
            print(f"You already guessed the letter '{user_guess}'. Try again.")
            continue
        
        guessed_letters.add(user_guess)
        
        if user_guess in answer:
            for index, letter in enumerate(answer):
                if letter == user_guess:
                    user_answer[index] = letter
            if "_" not in user_answer:
                print("Congratulations! You've guessed the word!")
                display_answer(answer)
                break
        else:
            wrong_guess += 1
            print("Wrong guess!")
            display_man(wrong_guess)
            
    if wrong_guess == max_wrong_guesses:
        print("Game Over! You've been hanged.")
        display_answer(answer)

if __name__ == "__main__":
    main()
