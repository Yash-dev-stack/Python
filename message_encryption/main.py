import random
import string 

char = ' ' + string.ascii_letters + string.punctuation + string.digits
char = list(char)
key = char.copy()
random.shuffle(key)


# ENCRYPTION 

original_message = input("Enter the message that you want to encrypt: ")
encrypt_message = ""

for letter in original_message:
    index = char.index(letter)
    encrypt_message += key[index]

print(f"original message: {original_message}")
print(f"encrypted message: {encrypt_message}")


# DECRYPTION 

encrypt_message = input("Enter the message that you want to decrypt: ")
original_message = ""

for letter in encrypt_message:
    index = key.index(letter)
    original_message += char[index]

print(f"original message: {encrypt_message}")
print(f"encrypted message: {original_message}")



