#For loop
fruits = ["Apple", "Banana", "Orange", "Mango"]

for fruit in fruits:
    print(fruit)

# Highest score
student_scores = [78, 65, 89, 86, 55, 91, 64, 89]

highest_score = 0

for score in student_scores:
    if score > highest_score:
        highest_score = score

print(f"The highest score is: {highest_score}")


# FizzBuzz task
for number in range(1, 101):

    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")

    elif number % 3 == 0:
        print("Fizz")

    elif number % 5 == 0:
        print("Buzz")

    else:
        print(number)

# Password generator

import random

letters = [
    "a", "b", "c", "d", "e", "f", "g", "h", "i",
    "j", "k", "l", "m", "n", "o", "p", "q", "r",
    "s", "t", "u", "v", "w", "x", "y", "z", "A", "B", "C", "D", "E", "F", "G", "H", "I",
    "J", "K", "L", "M", "N", "O", "P", "Q", "R",
    "S", "T", "U", "V", "W", "X", "Y", "Z"
]

numbers = [
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"
]

symbols = [
    "!", "@", "#", "$", "%", "^", "&", "*",
    "(", ")", "-", "_", "=", "+", "[", "]",
    "{", "}", "|", ";", ":", "'", '"',
    ",", ".", "<", ">", "/", "?", "`", "~"
]

print('Welcome to password generator!')

numbr_of_letters = int(input("How many letters do you want in your password?"))
numbr_of_symbols = int(input("How many symbols do you want in your password?"))
numbr_of_numbers = int(input("How many numbers do you want in your password?"))


Password = ""

for i in range(0, numbr_of_letters+1):
    Password += random.choice(letters)
for i in range(0, numbr_of_symbols+1):
        Password += random.choice(symbols)
for i in range(0, numbr_of_numbers+1):
            Password += random.choice(numbers)

Pass_key = list(Password)

random.shuffle(Pass_key)

shuffled = "".join(Pass_key)

print (f"your password is: {shuffled}")