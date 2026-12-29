# Control flow and logical operators

number = int(input("Enter a number: "))

if number % 2 == 0:
    print("This is an even number.")
else:
    print("This is an odd number.")


# BMI calculator
height = float(input("Enter your height in metres: "))
weight = float(input("Enter your weight in kilograms: "))

bmi = weight / (height ** 2)

if bmi < 18.5 & bmi > 25:
    print("You are underweight.")
else:
    print("You are overweight.")


# Roller coaster game

height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the roller coaster!")

    age = int(input("What is your age? "))

    if age < 12:
        bill = 5
    elif age <= 18:
        bill = 7
    else:
        bill = 12

    photo = input("Would you like a photo? Type y or n: ")

    if photo == "y":
        bill += 3

    print(f"Your final bill is ${bill}")

else:
    print("Sorry, you cannot ride the roller coaster.")


# Pizza ordering game
print("Welcome to Python Pizza Deliveries!")

size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

bill = 0

if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("Invalid pizza size.")

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is ${bill}.")


# Treasure island

print("Welcome to Treasure Island!")
print("Your mission is to find the treasure.")

choice1 = input(
    "You are at a crossroad. Where do you want to go? "
    "Type left or right: "
).lower()

if choice1 == "left":

    choice2 = input(
        "You arrive at a lake. Type wait to wait for a boat "
        "or swim to swim across: "
    ).lower()

    if choice2 == "wait":

        choice3 = input(
            "You arrive at an island with three doors: "
            "red, yellow and blue. Which door? "
        ).lower()

        if choice3 == "yellow":
            print("Congratulations! You found the treasure!")

        elif choice3 == "red":
            print("You entered a room full of fire. Game over!")

        elif choice3 == "blue":
            print("You were eaten by beasts. Game over!")

        else:
            print("That door does not exist. Game over!")

    else:
        print("You were attacked by a trout. Game over!")

else:
    print("You fell into a hole. Game over!")