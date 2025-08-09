#List Comprehensions
# Exercise 1: Square Roots of Even Numbers Given a list of numbers, 
# your task is to create a new list containing the square root of only the even numbers. 
# Remember, you'll need to import the math module to use math.sqrt().
import math
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_square_roots = [math.sqrt(num) for num in numbers if num % 2 == 0]
print(even_square_roots) 

#Exercise 2: Filtering and Capitalizing Names 
# You have a list of names. Your goal is to create a new list that only includes names 
# that start with the letter 'J' and have more than 4 letters, and you must convert these names to uppercase.

names = ["jason", "juan", "david", "jenna", "jessica", "daniel"]
filtered_names = [name.upper() for name in names if name.startswith('j') and len(name) > 4]
print(filtered_names)

#Exercise 3: Creating a Dictionary from a List of Tuples 
# You are given a list of tuples, where each tuple contains a key-value pair. Your task is to create a dictionary 
# from this list of tuples using a comprehension.

data = [('name', 'Alice'), ('age', 30), ('city', 'London')]
dictionary = {key: value for key, value in data}
print(dictionary)

   