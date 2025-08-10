import random
    
char_str="1234567890abcdefghijklmnopqrstuvwxyz@#$"
password = ""
length=int(input("enter length : "))

print(password)

for i in range(length):
    password += random.choice(char_str)

print("Your Generated Password is ",password)
