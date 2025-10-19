# Python Calculator

print("**********Calculator**********")

while True:
    operator = input('Enter an operator(+,-,*,/  and q for exit) ')
    
    if operator != "q":
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        

    match operator:
        case '+':
            print(f"The sum of given two numbers is: {num1 + num2}")
        case '-':
            print(f"The subtract of given two numbers is: {num1 - num2}")
        case '*':
            print(f"The multiplication of given two numbers is: {num1 * num2}")
        case '/':
            print(f"The divide of given two numbers is: {num1 / num2}")
        case 'q':
            break
        case _:
            print("Please choose a valid operator")
