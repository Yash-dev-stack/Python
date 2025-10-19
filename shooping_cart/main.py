

print("********Shooping Cart*********")

foods = []
prices = []
total = 0

while True:
    food = input("Enter the food name to buy (q for quit): ")
    if food.lower() == "q":
        break
    else:       
        price = float(input(f"Enter the price of the {food}: "))
        foods.append(food)
        prices.append(price)

print("-------Your Cart-------")

for i in range(len(foods)):
    print(f"{foods[i]}: {prices[i]}")
    total += prices[i]
       

print()
print(f"Your total is {total}")
