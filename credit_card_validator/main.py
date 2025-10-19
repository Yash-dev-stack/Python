# Python credit card program

# 1. Remove any '-' or ' '
# 2. Add all digits in the odd places
# 3. Double every second digit from right to left
#             (If result is a two digit number,
#              add the two-digit number together to get a single digit.) 
# 4. Sum the totals of steps 2 & 3
# 5. If sum is divisible by 10, the credit card # is valid 


sum_of_even = 0
sum_of_odd = 0
total = 0 

# Step 1 

card_number = input("Enter credit card number to check: ")
card_number = card_number.replace("-", "")
card_number = card_number.replace(" ", "")
card_number = card_number[::-1]


#  Step 2
for x in card_number[::2]:
    sum_of_odd += int(x)
    
# step 3
for x in card_number[1::2]:
    x = int(x) *2
    if x >= 10:
        sum_of_even += (1 + (x % 10))
    else: 
        sum_of_even += x
    
# Step 4
total = sum_of_even + sum_of_odd

# Step 5
if total % 10 == 0:
    print("Credit card is valid")
else:
     print("Invalid credit card number")
    