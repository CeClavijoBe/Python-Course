#generators

# Exercise 1: Creating a Custom Iterator Your task is to create a function called reverser() 
# that takes a string as input and returns an iterator that yields the characters of the string
# in reverse order. You'll need to use iter() and next() in your solution.
print("Reverser:")
def reverser(s):
    it = iter(s)
    stack = []
    for char in it:
        stack.append(char)
    while stack:
        yield stack.pop()
string = input("Enter a string: ")

for char in reverser(string):
    print(char, end=' ')    

# Exercise 2: Building a Generator Function
# Create a generator function called countdown() that takes a single integer as input and yields 
# numbers from that integer down to 1. This should be a generator, not a regular function that 
# returns a list.
print("\nCountdown:")
def countdown(n):
    while n > 0:
        yield n
        n -= 1
n = int(input("Enter a number for countdown: "))
for number in countdown(n):
    print(number, end=' ')

# Exercise 3: Infinite Generator
# The yield keyword allows us to create infinite sequences. 
# Your challenge is to create an infinite generator called power_of_two() that yields 
# successive powers of 2 (2, 4, 8, 16, 32...). You will need to use a while True loop inside your generator.
print("\nPower of Two:")
def power_of_two():
    n = 1
    while True:
        yield n
        n *= 2
x = int(input("How many powers of two to generate? "))     
for i, value in enumerate(power_of_two()):
    if i >= x: 
        break
    print(value, end=' ')