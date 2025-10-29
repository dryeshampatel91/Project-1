# print("Hello World :)")
# print("*" * 10)
# print ("Hello World")
# 2 + 3
# x = 1
# y = 2
# unit_price = 3
# print("Hello World")
# print("Hello")
# students_count = 1000
# rating = 4.99
# is_published = True
# course_name = "Python Programming"
# print(len(course_name))
# print(course_name[0])
# print(course_name[-1])
# print(course_name[0:3])
# print(course_name[0:])
# print(course_name[:3])
# first = "Yesha"
# last = "Patel"
# # full = first + last
# # print(full)
# # full = f"{first} {last}"
# # print(full)
# full = f"{len(first)} {3 + 5}"
# print(full)
# course = "Python Programming"
# course_capital = course.upper()
# print(course.uppper())
# print(course)
# print(course_capital)
# print(course.lower())
# print(course.title())
# print(course.strip())
# print(course.replace("p", "j"))
# course = "Python Programming"
# print("Python" in course)
# print(course.replace("P", "J"))
# print("Pro" in course)
# print("Java" not in course)
# print(10 + 3)
# print(10 - 3)
# print(10 * 3)
# print(10 / 3)
# print(10 // 3)
# print(10 % 3)
# print(10 ** 3)

# x = 10
# x = x + 3
# print(x)
# x += 3
# print(x)

# import math
# print(round(2.9))
# print(abs(-2.9))
# print(math.ceil(2.2))
# print(math.floor(2.9))

# x = input("x: ")
# print(type(x))

# y = x + 1
# y = int(x) + 1
# print(y)
# print(f"x: {x}, y: {y}")


# Conditions and If Statements
# temprature = 15
# if temprature > 30:
#     print("It's warm")
#     print("Drink water")
# elif temprature > 20:
#     print("It's Nice")
# else:
#     print("It's cold")
#     print("Wear warm clothes")
# print("Done")

# Trenary Operator:
# age = 12
# if age >= 18:
#     message = "Elligible"
# else:
#     message = "Not Elligible"

# age = 12
# message = "Elligible" if age >= 18 else "Not Elligible"
# print(message)

# Logical Operators: and, or, not
# high_income = False
# good_credit = False

# if high_income and good_credit:
#     print("Eligible")
# else:
#     print("Not eligible")

# if high_income or good_credit:
#     print("Eligible")
# else:
#     print("Not eligible")

# high_income = False
# good_credit = True
# student = False

# if not student:
#     print("Eligible")
# else:
#     print("Not eligible")

# if (high_income or good_credit) and not student:
#     print("Eligible")
# else:
#     print("Not eligible")


# if high_income or good_credit or not student:
#     print("Eligible")
# else:
#     print("Not eligible")


# if high_income and good_credit and not student:
#     print("Eligible")
# else:
#     print("Not eligible")


# Chaining comparison operators
# age should be between 18 and 65
# age = 22
# if age >= 18 and age < 65:
#     print("Eligibile")

# if 18 <= age < 65:
#     print("Eligibile")


# For Loops
# for number in range(3):
#     print("Attempt")

# for number in range(3):
#     print("Attempt", number)

# for number in range(3):
#     print("Attempt", number + 1)

# for number in range(3):
#     print("Attempt", number + 1, (number + 1) * ".")

# for number in range(1, 4):
#     print("Attempt", number, number * ".")

# for number in range(1, 10, 2):
#     print("Attempt", number, number * ".")

# successful = True
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("successful")
#         break

# successful = False
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("successful")
#         break
#     else:
#         print("Attempted 3 times but failed")

# successful = False
# for number in range(3):
#     print("Attempt")
#     if successful:
#         print("successful")
#         break
# else:
#     print("Attempted 3 times but failed")


# for x in range(1, 11):
#     print(f"{2}*{x}={2*x}")

# number = 12
# for x in range(1, 11):
#     print(f"{number}*{x}={number*x}")

# for number in range(1, 6):
#     print(number * number)

# for number in range(1, 6):
#     print(f"{number} * {number} = {number * number}")

# Nested Loops
# for x in range(5):
#     for y in range(3):
#         print(f"({x}, {y})")

# print(type(5))
# print(type(range(5)))

# iterables
# for x in range(5):
#     print(x)

# for x in "Yesha":
#     print(x)

# for x in [1, 2, 3, 4]:
#     print(x)

# While Loops
# number = 100
# while number > 0:
#     print(number)
#     number = number // 2


# command = ""
# while command != "quit":
#     command = input(">")
#     print("ECHO", command)

# command = ""
# while command.lower() != "quit":
#     command = input(">")
#     print("ECHO", command)

# while True:
#     command = input(">")
#     print("ECHO", command)
#     if command.lower() == "quit":
#         break

# count = 0
# for x in range(1, 10):
#     if x % 2 == 0:
#         count += 1
#         print(x)
# print(f"we have {count} even numbers")


# Defining your own functions
# def greet():
#     print("Hi there")
#     print("Welcome aboard")


# greet()


# def greet(first_name, last_name):
#     print(f"Hi {first_name} {last_name}")
#     print("Welcome aboard")


# greet("Yesha", "Patel")
# greet("John", "Smith")

# types of functions 1) Perform a task 2) Return a value

# def greet(name):
#     print(f"Hi {name}")


# greet("Yesha")


# def get_greeting(name):
#     return f"Hi {name}"


# message = get_greeting("Yesha")
# print(message)

# keyword arguments
# def increment(number, by):
#     return number + by

# print(increment(2, 1))

# Default arguments
# def increment(number, by=1):
#     return number + by


# print(increment(2))
# print(increment(2, 5))


# def multiply(x, y):
#     return x * y

# result = multiply(2, 3)
# print(result)

# def multiply(*numbers):
#     print(numbers)

# multiply(2, 3, 4, 5)

# def multiply(*numbers):
#     for number in numbers:
#         print(number)

# multiply(2, 3, 4, 5)

# def multiply(*numbers):
#     total = 1
#     for number in numbers:
#         total *= number
#     return total

# print(multiply(2, 3, 4, 5))
