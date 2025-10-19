questions = (
    ('1. How many zeros in one million ?'),
    ('2. Which planet comes after earth ? '),
    ('3. What is the name of our galaxy ? '),
    ('4. Which is the largest planet in our solar system ?'),
    ('5. What comes after 5 ?'))

options = (
    ('a. 10', 'b. 20', 'c. 6', 'd. 7'),
    ('a. mercury', 'b. venus', 'c. mars', 'd. jupiter'),
    ('a. Milky way', 'b. Andromeda', 'c. Kepler', 'd. Intersteller'),
    ('a. Mercury', 'b. Venus', 'c. Earth', 'd. Jupiter'),
    ('a. 10', 'b. 20', 'c. 6', 'd. 7'))


answers = ('c', 'c', 'a', 'd', 'c')

guesses = []

score = 0 

question_num = 0

for question in questions:
    print('----------------------')
    print(question)
    for option in options[question_num]:
        print(option)
    
    user_guess = input('Enter the answer (a, b, c, d): ').lower()

    if user_guess == answers[question_num]:
        score += 10
        print('Correct !!!')
    else: 
        print('Sorry !! you are wrong.')
        print(f"{answers[question_num]} is the correct option.")

    question_num += 1


print('----------------------')
print('------YOUR RESULT------')
print(f"Your score is {score}")
print('----------------------')