# # # # # print("Hello " + input("What is your name?") + "!")
# # # # # name = input("what is your name?")
# # # #
# # # # Ww = int("5")
# # # #
# # # # print (type(Ww))
# # #
# # # print ("Welcome to the tip calculator")
# # #
# # # bill = float(input("what was the total bill ?"))
# # #
# # # tip_percent = int(input("how much tip would you like to give ? 10, 12 or 15 ? "))
# # #
# # # people = int(input("how many people to split the bill ?"))
# # #
# # # tip_percent_result = tip_percent/100 * bill
# # #
# # # tip = tip_percent_result + bill
# # #
# # # people_split = float(tip_percent_result/people)
# # #
# # # print(f"Each person should pay {tip_percent_result}% of ${tip}")
# #
# #
# #
# #
# # import random
# # print("Input a 1 for Head & 0 for Tail")
# # coin_flip = input(random.randint(0, 1))
# #
# # if coin_flip == 1:
# #     print("Heads")
# # else:
# #     print("Tails")
#
# fruits = ["Strawberries", "Nectarines", "Apples", "Grapes", "Peaches", "Cherries", "Pears"]
# vegetables = ["Spinach", "Kale", "Tomatoes", "Celery", "Potatoes"]
#
# dirty_dozen = [fruits, vegetables]
#
# # print(dirty_dozen)
# # print(dirty_dozen[1])
# print(dirty_dozen[1][1])
# # print(dirty_dozen1][1])
from random import random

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


user = input("(0) for Rock, (1) for Paper, (2) for Scissors: ")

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