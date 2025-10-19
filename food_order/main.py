

menu = {
    "pizza": 99,
    "burger": 50,
    "momos": 30,
    "pasta": 60,
    "chowmein": 70,
    "popcorn": 45,
    "lemon water": 20
}

cart = []
total = 0

print('*********MENU*********')
for key, value in menu.items():
        print(f"{key:12} {value:.2f}")

print('**********************')

while True:
        order = input("Enter your order & (q for quit):  ").lower()
        
        if order == "q":
                break
        elif menu.get(order) is not None:
                cart.append(order) 
        elif menu.get(order) is None:
                print(f"Sorry, {order} is not available in our menu.")
        
for food in cart:
       total += menu.get(food)
       print(food, end=" ")

print()
print(f"Your total is: {total:.2f}")
    