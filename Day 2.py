# Day 2 — Data types and mathematical operations; practiced on Strings, integers, floats, booleans, type conversion, arithmetic, rounding and f-strings.

# data types
name = "Qawi"
age = 24
height = 1.75
is_learning = True


print(type(name))
print(type(age))
print(type(height))
print(type(is_learning))

# Type conversion
number = input("Enter a two-digit number: ")

first_digit = int(number[0])
second_digit = int(number[1])

result = first_digit + second_digit

print(result)

# BMI Calculator

height = float(input("Enter your height in metres: "))
weight = float(input("Enter your weight in kilograms: "))

bmi = weight / (height ** 2)

print(f"Your BMI is {bmi}")

#Mathematical operations
print(3 + 5)
print(7 - 4)
print(3 * 2)
print(6 / 3)
print(6 // 4)
print(2 ** 3)
print(10 % 3)

# Tip calculator

print("Welcome to the Tip Calculator!")

bill = float(input("What was the total bill? ₦"))
tip = int(input("What percentage tip would you like to give? "))
people = int(input("How many people are splitting the bill? "))

total_bill = bill + (bill * tip / 100)

amount_per_person = total_bill / people

final_amount = round(amount_per_person, 2)

print(f"Each person should pay: {final_amount}")