import random
import string

length = int(input("Enter length of password: "))

lower = string.ascii_lowercase
upper = string.ascii_uppercase
number = string.digits
symbol = string.punctuation

comb = lower + upper + number + symbol
pw = random.sample(comb, length)
password = "".join(pw)
print(f"Password: {password}")