#lambda
# Exercise 1: Sorting a List of Tuples
# You have a list of tuples, where each tuple contains a name and an age. Your goal is to sort this list based on the 
# age of each person. Use a lambda function as the key for the sort() method or the sorted() function.

people = [('Alice', 25), ('Bob', 30), ('Charlie', 20)]
#ascending order
people.sort(key=lambda x: x[1])
print("Sorted by age:", people)

#descending order
people.sort(key=lambda x: x[1], reverse=True)
print("Sorted by age:", people)

#Exercise 2: Calculating the Area of a Circle 
# Create a lambda function that calculates the area of a circle. The formula for the area of a circle is A=πr**2. 
# You will need to import the math module to access the value of π (as math.pi).
import math
area_circle = lambda r: math.pi * r ** 2
radius = float(input("Enter the radius of the circle: "))
print("Area of the circle:", area_circle(radius))

 #Exercise 3: Combining map() and filter()
# You have a list of numbers. Your task is to perform two operations in one line using map(), filter(), and lambda functions:
# Filter the list to keep only the numbers that are divisible by 3.
# Square the remaining numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
filtered_squared = list(map(lambda x: x ** 2, filter(lambda x: x % 3 == 0, numbers)))
print("Filtered and squared numbers:", filtered_squared)