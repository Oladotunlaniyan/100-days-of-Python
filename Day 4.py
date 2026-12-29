#Heads or Tails game
import random

coin = random.randint(0, 1)

if coin == 0:
    print("Heads")
else:
    print("Tails")

# Who will pay the bill game

names = ["Qawi", "John", "David", "Sarah", "Mary"]

person_paying = random.choice(names)

print(f"{person_paying} is going to buy the meal today!")

# List indexing

fruits = ["Apple", "Banana", "Orange", "Mango"]

print(fruits[0])
print(fruits[1])
print(fruits[-1])

# Adding items to lists
fruits = ["Apple", "Banana", "Orange"]

fruits.append("Mango")

fruits.extend(["Pineapple", "Watermelon"])

print(fruits)

# Nested lists
fruits = [
    "Strawberries",
    "Nectarines",
    "Apples",
    "Grapes",
    "Peaches",
    "Cherries",
    "Pears"
]

vegetables = [
    "Spinach",
    "Kale",
    "Tomatoes",
    "Celery",
    "Potatoes"
]

dirty_dozen = [fruits, vegetables]

print(dirty_dozen)
print(dirty_dozen[0][0])
print(dirty_dozen[1][2])


# Rock paper scissors

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""


user = int(input("(0)for Rock, (1) for Paper, (2) for Scissors: "))

computer = random.randint(0,2)

if user == computer:
    print("Try Again!")
elif user == 0 & computer == 1:
    print("Computer Wins!")
elif user == 1 & computer == 2:
    print("Computer Wins!")
elif user == 2 & computer == 0:
    print("User Wins!")
elif user == 1 & computer == 0:
    print("User Wins!")
elif user == 2 & computer == 1:
    print("User Wins!")

