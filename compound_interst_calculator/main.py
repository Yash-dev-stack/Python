
while True:
    principle = 0
    rate = 0
    time = 0

    while principle <= 0:
        principle = float(input("Enter the principle amount: "))
        if principle <= 0:
            print("Prnciple amount should be greater than 0 ")

    while rate <= 0:
        rate = float(input("Enter the interest rate : "))
        if rate <= 0:
            print("Interest rate should be greater than 0 ")

    while time <= 0:
        time = float(input("Enter the time in years: "))
        if time <= 0:
            print("Time  should be greater than 0 ")
    
    total = principle * pow((1 + rate / 100), time)
    print(f"Balance after {time} years at {rate}% of interest rate is : {total}")

    again = input("Do ypu want to calculate again (y/n): ")
    if again == 'n':
        print("Thank you")
        break
