# # ANSWER NO: 1

# name = "Alex"
# number = 30
# print(f"The instructor is {name}, there are {number} students in the python class!")

# # ANSWER NO: 2

# students_morning = 15
# students_evening = 25

# students_morning, students_evening = students_evening, students_morning

# print(f"Before Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")

# print(f"After Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")

# # ANSWER NO: 3

# Python = 25
# Java = 18 
# AI = 12

# print(f"python = {Python}, Java = {Java}, AI = {AI}")

# # ANSWER NO: 4

# age = 21
# course_rating = 4.9
# course_name = "Python Programming" 

# print(f"{age} is  type of {type(age)}")
# print(f"{course_rating} is type of {type(course_rating)}")
# print(f"{course_name} is type of {type(course_name)}")

# # ANSWER NO: 5

# age = 21
# course_rating = 4.9
# course_name = "Python Programming" 

# print(f"{age} is  type of {type(age)}")
# print(f"{course_rating} is type of {type(course_rating)}")
# print(f"{course_name} is type of {type(course_name)}")

# # ANSWER NO: 6

# string = "100"
# integer = 42
# print(f"--Integer value: {string}, Type: {type(100)}")
# print(f"--String value: {integer}, Type: {type("42")}")

# # ANSWER NO: 7

# float_value = 9.75
# integer_value = 50

# float_to_int = int(float_value)
# int_to_float = float(integer_value)

# print(f"Float to Int: {float_to_int}, Type: {type(float_to_int)}")
# print(f"Int to Float: {int_to_float}, Type: {type(int_to_float)}")

# # ANSWER NO: 8

# integer_true = 1
# integer_false = 0
# print(f"True as an integer: {integer_true}")
# print(f"False as an integer: {integer_false}")

# # ANSWER NO: 9

# words = "Python" + ", " + "is" + ", " + "amazing"

# words_string = (words)
# print(f"List to String: {words_string}")

# words_list = words_string.split(", ")
# print(f"String to List: {words_list}")

# # ANSWER NO: 10

# dictionary = {"name": "Likhibra", "age": 5, "language": "Python"}

# keys_list = list(dictionary.keys())
# values_list = list(dictionary.values())

# print(f"Keys: {keys_list}")
# print(f"Values: {values_list}")

# # ANSWER NO: 11

# Addition = 10 + 5
# Subtraction = 9 - 4
# Multiplication = 10 * 5
# Division = 5 / 2
# Modulus = 2 // 3
# print(f"Addition: {Addition}\nSubtraction: {Subtraction}\nMultiplication: {Multiplication}\nDivision: {Division}\nModulus: {Modulus}")

# # ANSWER NO: 12

# y = 10
# z = 5

# print(f"{y} > {z}: {y > z}")
# print(f"{y} < {z}: {y < z}")
# print(f"{y} == {y}: {y == z}")
# print(f"{y} != {z}: {y != z}")
# print(f"{y} >= {z}: {y >= z}")
# print(f"{y} <= {z}: {y <= z}")

# # ANSWER NO: 13

# print(f"True and False: {True and False}")
# print(f"True or False: {True or False}")
# print(f"Not True: {not True}")

# # ANSWER NO: 14

# value = 10
# print(f"Initial Value: {value}")

# value += 5
# print(f"After += : {value}")

# value -= 3
# print(f"After -= : {value}")

# value *= 2
# print(f"After *= : {value}")

# value /= 3
# print(f"After /= : {value}")

# value %= 8
# print(f"After %= : {value}")

# # ANSWER NO: 15

# y = 5
# z = 3
# a = 1

# print(f"{y} & {z} = {y & z}")
# print(f"{y} | {z} = {y | z}")
# print(f"{y} ^ {z} = {y ^ z}")
# print(f"{y} << {a} = {y << a}")
# print(f"{y} >> {a} = {y >> a}")

# # ANSWER NO: 16

# number = int(input("What is your number? \n"))
# if number % 2 == 0:
#     print(f"{number} is an even number.")
# else:
#     print(f"{number} is an odd number.")
    
# # ANSWER NO: 17

# numbers = input("Enter three numbers: ")
# largest = 12

# print(f"The largest number is {largest}.")

# #  ANSWER NO: 18

# input("Enter a year: ")
# input("2024 is a leap year")

# # ANSWER NO: 19
# input("Enter your score: ")
# input("Score: 84 -> Grade: B")

# # ANSWER NO:20
# email = "neche@example.com"
# domain = email

# print(f"Domain: {domain.split('@')[1]}")

# # ANSWER NO: 21
# review = "The quality of this product is amazing. Quality control was top-notch, and the overall quality exceeded my expectations."

# count = review.lower().count("quality")
# print(f"The word 'quality' appears {count} times.")

# # ANSWER NO: 22

# print("Items       Price")
# print("------------------")
# print(f"Laptop  ${1200.99}")
# print(f"Mouse   ${25.50:.2f}")

# # ANSWER NO: 23

# sentence = "Lkhibra Academy is great"

# reversed_sentence = " ".join(sentence.split()[::-1])
# print(reversed_sentence)

# # ANSWER NO:24
# text = "Loving #Python and #Coding at #LkhibraAcademy"

# words = text.split()

# hashtags = []
# for word in words:
#     if word.startswith("#"):
#         hashtags.append(word)

# print(f"Hashtags: {hashtags}")

# # ANSWER NO:25

# password = input("Enter a password: ")

# has_number = any(char.isdigit() for char in password)
# has_special = any(not char.isalnum() for char in password)
# is_long_enough = len(password) >= 8

# if is_long_enough and has_number and has_special:
#     print("Password is strong.")
# else:
#     print("Password is weak.")
    
# # ANSWER NO:26
# text = "  Hello   World  !  "

# cleaned = " ".join(text.split())
# print(cleaned)

# # ANSWER NO:27

# text = "lkhibra academy python training"

# title_text = text.title()
# print(title_text)

# # ANSWER NO:28

# text = "I love Python programming"

# new_text = text.replace("Python", "Java")
# print(new_text)

# # ANSWER NO:29

# filename = input("Enter a filename: ")

# if filename.startswith("report") and filename.endswith(".pdf"):
#     print("This is a valid report PDF file.")
# else:
#     print("This is not a valid report PDF file.")


# text = input("Enter a word or phrase: ")

# cleaned = text.replace(" ", "").lower()

# if cleaned == cleaned[::-1]:
#     print(f"{text} is a palindrome!")
# else:
#     print(f"{text} is not a palindrome.")
    
# shopping_cart = ["car", "food", "apples", 12, 14, 29, 23, 0, ["parle-g", "fibre_active"], {}]

# text = input("Mom i wanna get a car and fibre_active")
# print(f"{shopping_cart[0].upper()} and {shopping_cart[8][1].upper()}")

# shopping_cart = ["car", "food", "apples", 12, 14, 29, 23, 0, ["parle-g", "fibre_active"], {}]

# for element in shopping_cart:
#     print(f"element: {type(element)}")
    
# for i in range(1,5):
#     print(i)
    
# y = [1,6]
#  for i in range(1,6)
 
 
# for i in range(1, 6):
#     print(i)
        
# for i in range(1, 6):
#     if i % 2 != 0:
#          print(f"{i} is an odd number")
#     else:
#           print(f"{i} is an even number")

# [i for i in range(1,7) if i%2 !=0]


# import this


# shopping_cart = ["car", "food", "apples", 12, 14, 29, 23, 0, ["parle-g", "fibre_active"], {}]

# user_input = input("tell me something?")
# while user_input != "quit":
#      user_input = input("tell me something?")
     
#      if type(int(user_input)) != str:
#          break

# tuple

# name = "rita", "austine", "loveth", "steph"

# print(name[2])

# name = 3,4,5,6
# print(name)

# x = ["apple", "cherry"]

# y = ["apple", "cherry"]

# # print(x is y)

# print(x==y)

# 3-4. Guest List: If you could invite anyone, living or deceased, to dinner,
# who would you invite? Make a list that includes at least three people you’d
# like to invite to dinner. Then use your list to print a message to each person,
# inviting them to dinner.

