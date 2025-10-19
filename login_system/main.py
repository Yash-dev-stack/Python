# Python login sign up system

print("Sign up!")
username = input("Enter your name: ")
password = input("Enter your password: ")

print("Your account is successfully created.")

print("Login now!")

username2 = input("Enter your name: ")
password2 = input("Enter your password: ")

if username == username2 and password == password2:
    print("Logged in successfully")
else:
    print("Invalid credentials")