# 1. Print a Greeting
print("Hello, Python World!")

# ----------------------------

# 2. Variables and Output
name = "Wesley"
age = 18
country = "Kenya"

print(f"My name is {name}, I am {age} years old, and I live in {country}.")

# ----------------------------

# 3. Basic Arithmetic
a = 8
b = 4

sum_result = a + b
difference = a - b
product = a * b
division = a / b

print("Sum =", sum_result)
print("Difference =", difference)
print("Product =", product)
print("Division =", division)

# ----------------------------

# 4. Even or Odd Checker
num = 8

if num % 2 == 0:
    result = "even"
else:
    result = "odd"

print(num, "is", result)

# ----------------------------

# 5. Simple Calculator
x = 12
y = 4

print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)

# ----------------------------

# 6. List Operations
fruits = ["Apple", "Mango", "Banana", "Orange", "Guava"]

print(fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[len(fruits) - 1])

fruits.append("Watermelon")
print("Added fruit:", fruits)

fruits.pop(2)
print("After removing fruit:", fruits)

# ----------------------------

# 7. Loop Through Numbers
for number in range(1, 11):
    print(number)

# ----------------------------

# 8. Sum of Numbers
sum_numbers = 0

for number in range(1, 21):
    sum_numbers = sum_numbers + number

print("The sum is:", sum_numbers)

# ----------------------------

# 9. Multiplication Table
number = 5

for i in range(1, 11):
    answer = number * i
    print(number, "x", i, "=", answer)

# ----------------------------

# 10. Function: Square of a Number
def square(n):
    result = n ** 2
    return result

print("Square of 4 =", square(4))

# ----------------------------

# 11. Count Vowels
word = "education"
vowels = "aeiou"
count = 0

for char in word.lower():
    if char in vowels:
        count += 1

print("Total vowels:", count)

# ----------------------------

# 12. Dictionary Practice
student = {
    "name": "Seth",
    "age": 20,
    "course": "MIT"
}

for key in student:
    print(key, ":", student[key])

# ----------------------------

# 13. Find the Largest Number
numbers = [4, 7, 1, 9, 3]

largest = max(numbers)
print("Largest number is:", largest)

# ----------------------------

# 14. Password Checker
password = "hp101"

if len(password) >= 8:
    print("Password is strong")
else:
    print("Password is too short")

# ----------------------------

# 15. Number Guessing Game
secret_number = 5
guess = int(input("Enter your guess: "))

if guess == secret_number:
    print("Correct!")
elif guess > secret_number:
    print("Too high")
else:
    print("Too low")

# ----------------------------

# Optional Challenge: FizzBuzz
for i in range(1, 51):

    if i % 15 == 0:
        print("FizzBuzz")

    elif i % 3 == 0:
        print("Fizz")

    elif i % 5 == 0:
        print("Buzz")

    else:
        print(i)