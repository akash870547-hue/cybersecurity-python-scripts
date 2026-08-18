import random
import string 

print("simple password generator")

#user se password length lena 
length = int(input("Enter password length: "))

#character set ka set 
letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

all_characters = letters + digits + symbols
password = ""

#loop se password generate 4

for i in range(length):
    random_char = random.choice(all_characters)
    password = password + random_char

print("generated password:", password )    


