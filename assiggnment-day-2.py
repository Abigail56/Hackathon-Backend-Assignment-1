# # ANSWER NO:1

# names = ["Rita", "Chidinma", "Loveth"]
# print(f"Hi {names[0]}, you're invite for a dinner at mine play.")
# print(f"Hi {names[1]}, you're invite for a dinner at mine play.")
# print(f"Hi {names[2]}, you're invite for a dinner at mine play.")

# # ================================================================================================
# # ANSWER NO:2

# # INVITATION
# names = ["Rita", "Chidinma", "Loveth"]
# print(f"Hi {names[0]}, you're invited for dinner at my place.")
# print(f"Hi {names[1]}, you're invited for dinner at my place.")
# print(f"Hi {names[2]}, you're invited for dinner at my place.")

# # NOTIFICATION OF ABSENCE
# print(f"{names[2]} can't make the dinner for some personal reason.")

# # REPLACE
# names.insert(2, "Anthony") 
# print(f"Hi {names[0]}, you're invited for dinner at my place.")
# print(f"Hi {names[1]}, you're invited for dinner at my place.")
# print(f"Hi {names[2]}, you're invited for dinner at my place.")

# # ============================================================================================
# # ANSWRER  NO:3
# names = ["Rita", "Chidinma", "Loveth"]

# print("Hi guys, i found a bigger table for us!")
# names.insert(0, "Anthony")
# names.insert(2, "Neche")
# names.append("Ijeoma")

# for name in names:
#     print(f"Hi {name}, you're invited for dinner at my place.")

# # ================================================================================================
# # ANSWER NO:4
# names = ["Anthony", "Rita", "Neche", "Chidinma", "Loveth", "Ijeoma"]

# print("I am so sorry guys for the mix-up, just got information that the dinner reservation is only for two people.")

# while len(names) > 2:
#     removed_guest = names.pop(0)
#     print(f"Hi {removed_guest}, so sorry but I had to let you know your invitation no longer stands due to unforeseen circumstances.")

# for name in names:
#     print(f"Hi {name}, great news — you're still invited for dinner at my place!")
    
# del names[0]
# del names[0]
# print(names)

# # ===============================================================================================
# # ANSWER NO:5
# places = ["Canada", "Cape Town", "UK", "Luxembourge", "Germany"]
# # a.
# print(places)
# # b.
# print(sorted(places))

# # c.
# print(places)

# # d.
# print(sorted(places, reverse=True))

# # e.
# print(places)

# # f.
# places.reverse()
# print(places)

# # g.
# places.sort()
# print(places)

# # i.
# places.sort(reverse=True)
# print(places)

# # ==================================================================================================
# # ANSWER NO:6

# names = ["Anthony", "Rita", "Neche", "Chidinma"]

# print(f"I'm inviting {len(names)} people to dinner.")
 
# #  ===============================================================================================
# #  ANSWER NO:7

# countries = ["Nigeria", "Japan", "Brazil", "Norway", "Germany"]
# # a.
# print(countries)

# ## b.
# print(sorted(countries))

# # # c.
# print(countries)

# # # d.
# print(sorted(countries, reverse=True))

# # # e.
# print(countries)

# # ===================================================================================================
# # ANSWER NO:8
# # a.
# for i in range(1, 21):
#     print(i)
# # b.
# numbers = list(range(1, 1000001))

# for number in numbers:
#     print(number)

# # c.
# digits = [1, 1000001]
# print("Minimum number:", min(digits))
# print("Maximum number:", max(digits))
# print("Sum Number:", sum(digits))

# # d.
# odd_numbers = list(range(1, 21, 2))

# for number in odd_numbers:
#     print(number)

# # e.
# mutiples_of_threes = list(range(3, 31, 3))
# for number in mutiples_of_threes:
#     print(number)
    
# # f.
# integers = list(range(1, 11))
# for number in integers:
#     print(number ** 3)

# # g.
# cubes = [y**3 for y in range(1, 11)]
# print(cubes)

# # =====================================================================================================
# # ANSWER NO:9
# # a.
# nurses = ["Blessing", "Flora", "Adaeze", "Gift", "Divine", "Grace", "Chinelo"]
# print(f"The first three items in the list are: {nurses[:3]}")

# # b.
# nurses = ["Blessing", "Flora", "Adaeze", "Gift", "Divine", "Grace", "Chinelo"]
# print(f"Three items from the middle of the list are: {nurses[2:5]}")

# # c.
# nurses = ["Blessing", "Flora", "Adaeze", "Gift", "Divine", "Grace", "Chinelo"]
# print(f"The last three items in the list are: {nurses[4:]}")


# # ========================================================================================================
# # ANSWER NO:10
# # a.
# pizzas = ["Veggie Pizza", "Barbecue Chicken Pizza", "Detroit-Style Pizza", "Pepperoni Pizza"]
# friend_pizzas = pizzas[:]
# pizzas.append("Roman Pizza")
# friend_pizzas.append("Cheese Pizza")

# print("My favorite pizzas are:")
# for pizza in pizzas:
#     print(pizza)

# print("\nMy friend's favorite pizzas are:")
# for pizza in friend_pizzas:
#     print(pizza)

# # ==================================================================================================
# # ANSWER NO:11.
# my_foods = ['pizza', 'falafel', 'carrot cake']

# friend_foods = my_foods[:]

# print("\nMy favorite foods are:")

# for food in my_foods:
#     print(food)

# print("My friend's favorite foods are:")

# for food in friend_foods:
#     print(food)

# # ====================================================================================================
# # ANSWER NO:12
# foods = ("Rice", "Beans", "Indomie", "Soup", "Plantain")
# print("Original_menu")
# for food in foods:
#   print(foods)

# foods = ("Rice", "Beans", "Indomie", "Yam", "Plantain")
# print("\nModified foods:")
# foods[2] = "Moi-Moi"

# foods = ("Rice", "Beans", 'burger', "fish", "Plantain")

# print("\nRewritten menu:")

# for food in foods:
#     print(food)

# # ====================================================================================================
# # ANSWER NO:13

# # a.
# car = 'subaru'

# print("Is car == 'subaru'? I predict True.")
# print(car == 'subaru')

# print("\nIs car == 'audi'? I predict False.")
# print(car == 'audi')

# print("\nIs car != 'audi'? I predict True.")
# print(car != 'audi')

# print("\nIs car == 'Subaru'? I predict False.")
# print(car == 'Subaru')

# print("\nIs car.lower() == 'subaru'? I predict True.")
# print(car.lower() == 'subaru')

# print("\nIs len(car) == 6? I predict True.")
# print(len(car) == 6)

# print("\nIs len(car) > 10? I predict False.")
# print(len(car) > 10)

# print("\nIs 's' in car? I predict True.")
# print('s' in car)

# print("\nIs 'z' in car? I predict False.")
# print('z' in car)

# print("\nIs car.startswith('sub')? I predict True.")
# print(car.startswith('sub'))

# # b.
# fruit = 'apple'

# print("Is fruit == 'apple'? I predict True.")
# print(fruit == 'apple')

# print("\nIs fruit == 'banana'? I predict False.")
# print(fruit == 'banana')

# print("\nIs fruit != 'banana'? I predict True.")
# print(fruit != 'banana')

# print("\nIs fruit != 'apple'? I predict False.")
# print(fruit != 'apple')


# # Tests using the lower() method
# name = 'Chinecherem'

# print("\nIs name.lower() == 'chinecherem'? I predict True.")
# print(name.lower() == 'chinecherem')

# print("\nIs name.lower() == 'john'? I predict False.")
# print(name.lower() == 'john')


# # Numerical tests
# age = 25

# print("\nIs age == 25? I predict True.")
# print(age == 25)

# print("\nIs age != 25? I predict False.")
# print(age != 25)

# print("\nIs age > 20? I predict True.")
# print(age > 20)

# print("\nIs age < 20? I predict False.")
# print(age < 20)

# print("\nIs age >= 25? I predict True.")
# print(age >= 25)

# print("\nIs age <= 20? I predict False.")
# print(age <= 20)

# # Tests using 'and'
# print("\nIs age > 20 and age < 30? I predict True.")
# print(age > 20 and age < 30)

# print("\nIs age > 30 and age < 40? I predict False.")
# print(age > 30 and age < 40)

# # Tests using 'or'
# print("\nIs age < 20 or age > 30? I predict False.")
# print(age < 20 or age > 30)

# print("\nIs age < 20 or age == 25? I predict True.")
# print(age < 20 or age == 25)

# # Test whether an item is in a list
# fruits = ['apple', 'banana', 'orange', 'mango']

# print("\nIs 'apple' in fruits? I predict True.")
# print('apple' in fruits)

# print("\nIs 'grape' in fruits? I predict False.")
# print('grape' in fruits)

# # Test whether an item is NOT in a list
# print("\nIs 'grape' not in fruits? I predict True.")
# print('grape' not in fruits)

# print("\nIs 'banana' not in fruits? I predict False.")
# print('banana' not in fruits)


# # =======================================================================================================
# # ANSWER NO:14
# # a.
# alien_color = ["Red", "Green", "Yellow"]
# if "green" in alien_color:
# 	print("The player just earned 5 point")
# # b.
# alien_color = 'Red'

# if alien_color == 'Green':
#     print("You just earned 5 points!")

# # c.
# alien_color = ["Red", "Green", "Yellow"]
# if "Red" in alien_color:
# 	print("The player just earned 5 point for shooting the alien")

# #  d.     
# alien_color = 'yellow'

# if alien_color == 'green':
#     print("You just earned 5 points!")
# else:
#     print("You just earned 10 points!")

# # e.
# alien_color = ["Red", "Green", "Yellow"]
 
# if "Green" in alien_color:
#   print("The player earned 5 points")
# elif "Red" in alien_color:
#   print("The player earned 10 points")
# else:
#   print("The player earned 15 points" )

# # f.
# age = 45

# if age < 2:
#     print("You are a baby.")
# elif age < 4:
#     print("You are a toddler.")
# elif age < 13:
#     print("You are a kid.")
# elif age < 20:
#     print("You are a teenager.")
# elif age < 65:
#     print("You are an adult.")
# else:
#     print("You are an elder.")

# # g.
# favorite_fruits = ["Watermelon", "Cucumber", "Apple"]
# if "Watermelon" in favorite_fruits:
#     print("Yeeee, i really love Watermelon")
# if "Cucumber" in favorite_fruits:
#     print("Yeeee, i really love Cucumber")
# if "Apple" in favorite_fruits:
#     print("Yeeee, i really love Apple")


# # =========================================================================================================
# # ANSWER NO:15

# # a.
# usernames = ["admin", "jane", "maria", "amara", "ada", "precious"]

# for username in usernames:
#     if username == 'admin':
#         print("Hello Admin, would you like to see a status report?")
#     else:
#         print(f"Hello {username.title()}, thank you for logging in again.")

# # b.
# usernames = []

# if usernames:
#     for username in usernames:
#         if username == 'admin':
#             print(f"Hello {username}, would you like to see a status report today?")
#         else:
#             print(f"Hello {username}, thank you for logging in again.")
# else:
#     print("We need to find some users!")

# #  c.
# current_users = ["David89", "Chidi10", "Dubem001", "Mark31", "Prince02", "Emmanul22"]
# new_users = ["David89", "Happiness210", "Rita01", "Mark31", "Stanley12", "Temi2"]
# for username in new_users:
# 	if username.lower() in [user.lower() for user in current_users]:
# 		print(f"The username {username} is already in use. Please enter a new username.")
# 	else:
# 		print(f"The username {username} is available.")

# # d.

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# for number in numbers:
#     if number == 1:
#         print(f"{number}st")
#     elif number == 2:
#         print(f"{number}nd")
#     elif number == 3:
#         print(f"{number}rd")
#     else:
#         print(f"{number}th")

# # ===========================================================================================================
# # ANSWER NO:16

# # a.
# prompt = "\nPlease enter a pizza topping:"
# prompt += "\n(Enter 'quit' when you are finished.) "

# while True:
#     topping = input(prompt)
    
#     if topping == 'quit':
#         break
#     else:
#         print(f"We'll add {topping.title()} to your pizza!")

# # b.
# while True:
#     age = input("\nPlease enter your age (or 'quit' to exit): ")
    
#     if age == 'quit':
#         break
    
#     age = int(age)
    
#     if age < 3:
#         print("Your ticket is free!")
#     elif age <= 12:
#         print("Your ticket costs $10.")
#     else:
#         print("Your ticket costs $15.")

# # c.
# age = 78


# while age != 'quit':
#     age = input("\nPlease enter your age (or 'quit' to exit): ")
    
#     if age == 'quit':
#         break
    
#     age = int(age)
    
#     if age < 3:
#         print("Your ticket is free!")
#     elif age <= 12:
#         print("Your ticket costs $10.")
#     else:
#         print("Your ticket costs $15.")

# # d.
# digit = 1
# while True:
#     print(digit)
#     digit += 1
    
# # ===========================================================================================================
# #  ANSWER NO:17

# # a.
# sandwich_orders = ["hamburger", "grilled cheese", "hot dog", "turkey", "pepito", "veggie burger"]
# finished_sandwiches = []

# for sandwich in sandwich_orders:
#     sandwich = sandwich.title()

#     print(f"I made your {sandwich} sandwich.")
#     finished_sandwiches.append(sandwich)

# print("\nThe following sandwiches have been made:")
# for i, sandwich in enumerate(finished_sandwiches):
#     print(f"{i+1}: {sandwich}")
    

# # b.
# sandwich_orders = ["hamburger", "pastrami", "grilled cheese", "pastrami",  "hot dog", "turkey", "pepito", "pastrami", "veggie burger"]
# print("The deli has run out of pastrami")
# while "pastrami" in sandwich_orders:
#   sandwich_orders.remove("pastrami")

# print("The remaining sandwich orders are:")
# for i, sandwich in enumerate(sandwich_orders):
#   print(f"{i+1}: {sandwich}")

# # c.
# poll_users = {}

# polling_active = True

# while polling_active:
   
#     name = input("\nWhat is your name? ")
#     response = input("If you could visit one place in the world, where would you go? ")

#     poll_users[name] = response

#     repeat = input("Would you like to let another person respond? (yes/ no) ")
#     if repeat == 'no':
#         polling_active = False

# print("\n--- Poll Results ---")
# for name, response in poll_users.items():
#     print(f"{name} would like to visit {response}.")
    
# # ================================================================================================================
# # ANSWER NO: 18

# nums = [7, 11, 17, 20, 30]
# target = 18

# def two_sum(nums, target):
#     seen = {}

#     for e, number in enumerate(nums):
#         total = target - number
#         if total in seen:
#             return [seen[total], e]
#         seen[number] = e

#     return []

# print(two_sum(nums, target))
