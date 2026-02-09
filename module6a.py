#6.1
import random

def roll_dice():
    return random.randint(1, 6)

# Main program
result = 0
while result != 6:
    result = roll_dice()
    print(f"Rolled: {result}")

#6.2
import random

def roll_custom_dice(sides):
    return random.randint(1, sides)

# Main program
num_sides = int(input("Enter the number of sides on the dice: "))
result = 0

while result != num_sides:
    result = roll_custom_dice(num_sides)
    print(f"Rolled: {result}")

#6.3
def gallons_to_liters(gallons):
    return gallons * 3.785

# Main program
while True:
    gas_gallons = float(input("Enter gasoline amount in gallons (negative to quit): "))
    if gas_gallons < 0:
        break
    liters = gallons_to_liters(gas_gallons)
    print(f"{gas_gallons} gallons is {liters:.2f} liters.")

#6.4
def sum_of_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

# Main program
my_numbers = [5, 10, 15, 20]
result = sum_of_list(my_numbers)
print(f"The list is {my_numbers} and their sum is: {result}")

#6.5
def remove_odd_numbers(original_list):
    even_list = []
    for num in original_list:
        if num % 2 == 0:
            even_list.append(num)
    return even_list

# Main program
test_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
filtered_list = remove_odd_numbers(test_list)

print(f"Original list: {test_list}")
print(f"Filtered list (even only): {filtered_list}")

#6.6
import math

def calculate_unit_price(diameter_cm, price_euro):
    # Convert diameter to radius in meters
    radius_m = (diameter_cm / 2) / 100
    area_m2 = math.pi * (radius_m ** 2)
    return price_euro / area_m2

# Main program
d1 = float(input("Enter diameter of pizza 1 (cm): "))
p1 = float(input("Enter price of pizza 1 (€): "))

d2 = float(input("Enter diameter of pizza 2 (cm): "))
p2 = float(input("Enter price of pizza 2 (€): "))

unit_price1 = calculate_unit_price(d1, p1)
unit_price2 = calculate_unit_price(d2, p2)

print(f"\nPizza 1 unit price: {unit_price1:.2f} €/m²")
print(f"Pizza 2 unit price: {unit_price2:.2f} €/m²")

if unit_price1 < unit_price2:
    print("Pizza 1 provides better value for money.")
elif unit_price2 < unit_price1:
    print("Pizza 2 provides better value for money.")
else:
    print("Both pizzas have the same unit price.")