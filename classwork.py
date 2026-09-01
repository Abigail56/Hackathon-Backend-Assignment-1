
# PAGE = 283
# a.
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"- {self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"- {self.restaurant_name} is now open!\n")


restaurant = Restaurant("The Royal Queen Bar", "Rivers")

restaurant.describe_restaurant()
restaurant.open_restaurant()

# # b.

describe_restaurant1 = Restaurant("A Taste of Home", "Nigeria\n")
describe_restaurant2 = Restaurant("Dfame", "Portharcourt\n")
describe_restaurant3 = Restaurant("Ubong", "Calabar\n")

describe_restaurant1.describe_restaurant()
describe_restaurant2.describe_restaurant()
describe_restaurant3.describe_restaurant()

# c.
class User:
    def __init__(self, first_name, last_name, age, gender, height, weight):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight

    def describe_user(self):
        print(f"- My name is {self.first_name} {self.last_name} from Enugu, Nigeria.\n")
        print(f"- I am {self.age} years old, a {self.gender}, {self.height} tall, and I weigh {self.weight}.")

    def greet_user(self):
        print(f"- Hello, {self.first_name} {self.last_name}! Welcome back good to have you, your are {self.age} years old, your height is {self.height} and you weigh total of {self.weight}")


user1 = User("Abigail", "Chukwu", age=27, gender="female", height=170, weight=80)

user2 = User("Emeka", "Obi", age=23, gender="female", height=170, weight=70)

user3 = User("Ngozi", "Eze", age=28, gender="female", height=150, weight=67)

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()

# ====================================================================================================================
# PAGE = 291
# a.

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = 0

    def describe_restaurant(self):
        print(f"- {self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"- {self.restaurant_name} is now open!\n")

    def set_number_served(self, number_served):
        self.number_served = number_served
        
    def increment_number_served(self, number_served):
        self.number_served += number_served
        

restaurant = Restaurant("The Royal Queen Bar", "Rivers")

restaurant.describe_restaurant()
restaurant.open_restaurant()

restaurant.number_served = 25
print(f"Number served: {restaurant.number_served}")

restaurant.increment_number_served(150)
print(f"Number served: {restaurant.number_served}")


# b.

class User:
    def __init__(self, first_name, last_name, age, gender, height, weight, username, password):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.username = username
        self.password = password
        self.login_attempts = 0

    def describe_user(self):
        print(f"- My name is {self.first_name} {self.last_name} from Enugu, Nigeria.\n")
        print(f"- I am {self.age} years old, a {self.gender}, {self.height} tall, and I weigh {self.weight}.")

    def greet_user(self):
        print(f"- Hello, {self.first_name} {self.last_name}! Welcome back, good to have you. You are {self.age} years old, your height is {self.height}, and you weigh a total of {self.weight}")

    def increment_login_attempts(self):
        self.login_attempts += 1

    def reset_login_attempts(self):
        self.login_attempts = 0


user1 = User("Abigail", "Chukwu", age=27, gender="female", height=170, weight=80,
             username="abigailc", password="secure123")

user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
print(f"Login attempts: {user1.login_attempts}")
user1.describe_user()
user1.greet_user()

user1.reset_login_attempts()
print(f"Login attempts after reset: {user1.login_attempts}")

user2 = User("Emeka", "Obi", age=23, gender="female", height=170, weight=70,
             username="Emakechuk", password="emmydon3")

user2.increment_login_attempts()
user2.increment_login_attempts()
user2.increment_login_attempts()
user2.increment_login_attempts()

print(f"Login attempts: {user2.login_attempts}")
user2.describe_user()
user2.greet_user()

user2.reset_login_attempts()
print(f"Login attempts after reset: {user2.login_attempts}")

user3 = User("Ngozi", "Eze", age=28, gender="female", height=150, weight=67, username = "Ngoeze", password = "Eze4life")

user3.increment_login_attempts()
user3.increment_login_attempts()
user3.increment_login_attempts()
user3.increment_login_attempts()

print(f"Login attempts: {user3.login_attempts}")
user3.describe_user()
user3.greet_user()

user3.reset_login_attempts()
print(f"Login attempts after reset: {user3.login_attempts}")

# ===============================================================================================================
# PAGE = 301
# a.

class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"- {self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"- {self.restaurant_name} is now open!\n")


restaurant = Restaurant("The Royal Queen Bar", "Rivers")

restaurant.describe_restaurant()
restaurant.open_restaurant()


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = ["Vanilla", "chocolate", "strawberry"]

    def display(self):
        print(f"The ice stand offers the following flavors:")
        for i, flavor in enumerate(self.flavors):
             print(f"{1+i}. {flavor}")


ice_cream_stand = IceCreamStand("The Royal Queen Bar", "Rivers")
ice_cream_stand.describe_restaurant()
ice_cream_stand.open_restaurant()
ice_cream_stand.display()

# b.
class User:
    def __init__(self, first_name, last_name, age, gender, height, weight):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight

    def describe_user(self):
        print(f"- My name is {self.first_name} {self.last_name} from Enugu, Nigeria.\n")
        print(f"- I am {self.age} years old, a {self.gender}, {self.height} tall, and I weigh {self.weight}.")

    def greet_user(self):
        print(f"- Hello, {self.first_name} {self.last_name}! Welcome back good to have you, your are {self.age} years old, your height is {self.height} and you weigh total of {self.weight}")


user1 = User("Abigail", "Chukwu", age=27, gender="female", height=170, weight=80)

user2 = User("Emeka", "Obi", age=23, gender="female", height=170, weight=70)

user3 = User("Ngozi", "Eze", age=28, gender="female", height=150, weight=67)

user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()


class Admin(User):
    def __init__(self, first_name, last_name, age, gender, height, weight):
        super().__init__(first_name, last_name, age, gender, height, weight)
        self.priviledge = ["can add post", "can delete post", "can ban user", "can edit user", "can edit post"]
    def show_priviledges(self):
        list_priviledges = self.priviledge
        print(f"\nThe admin has the following priviledges:")
        for i, priviledge in enumerate(list_priviledges):
            print(f"{1+i} {priviledge}")

admin = Admin("Abigail", "Chukwu", age=27, gender="female", height=170, weight=80)
admin.describe_user()
admin.greet_user()
admin.show_priviledges()

# c.

class Privileges:
    def __init__(self):
        self.privileges = ["can add post", "can delete post", "can ban user", "can edit user", "can edit post"]

    def show_privileges(self):
        list_privileges = self.privileges
        print(f"\nThe admin has the following privileges:")
        for i, privilege in enumerate(list_privileges):
            print(f"{i + 1}. {privilege}")


privileges = Privileges()
privileges.show_privileges()
    
# d.
class Car:
    """A simple attempt to represent a car."""

    def __init__(self, make, model, year):
        """Initialize attributes to describe a car."""
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        """Return a neatly formatted descriptive name."""
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()

    def read_odometer(self):
        """Print a statement showing the car's mileage."""
        print(f"This car has {self.odometer_reading} miles on it.")

    def update_odometer(self, mileage):
        """Set the odometer reading to the given value."""
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        """Add the given amount to the odometer reading."""
        self.odometer_reading += miles


class Battery:
    """A simple attempt to model a battery for an electric car."""

    def __init__(self, battery_size=40):
        """Initialize the battery's attributes."""
        self.battery_size = battery_size

    def describe_battery(self):
        """Print a statement describing the battery size."""
        print(f"This car has a {self.battery_size}-kWh battery.")

    def get_range(self):
        """Print a statement about the range this battery provides."""
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225

        print(f"This car can go about {range} miles on a full charge.")
        
    def upgrade_battery(self):
        """Upgrade the battery to 65 kwh, if it isn't already."""
        if self.battery_size != 65:
            self.battery_size = 65


class ElectricCar(Car):
    """Represent aspects of a car, specific to electric vehicles."""

    def __init__(self, make, model, year):
        """
        Initialize attributes of the parent class.
        Then initialize attributes specific to an electric car.
        """
        super().__init__(make, model, year)
        self.battery = Battery()


my_leaf = ElectricCar('nissan', 'leaf', 2024)
print(my_leaf.get_descriptive_name())
my_leaf.battery.describe_battery()
my_leaf.battery.get_range()

my_leaf.battery.upgrade_battery()
my_leaf.battery.get_range()


# =============================================================================================================
# PAGE = 310
# a.
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"- {self.restaurant_name} serves {self.cuisine_type} food.")

    def open_restaurant(self):
        print(f"- {self.restaurant_name} is now open!\n")

# b.

class User:
    def __init__(self, first_name, last_name, age, gender, height, weight):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight

    def describe_user(self):
        print(f"- My name is {self.first_name} {self.last_name} from Enugu, Nigeria.\n")
        print(f"- I am {self.age} years old, a {self.gender}, {self.height} tall, and I weigh {self.weight}.")

    def greet_user(self):
        print(f"- Hello, {self.first_name} {self.last_name}! Welcome back good to have you, your are {self.age} years old, your height is {self.height} and you weigh total of {self.weight}")


class Privileges:
    def __init__(self):
        self.privileges = ["can add post", "can delete post", "can ban user", "can edit user", "can edit post"]

    def show_privileges(self):
        print("\nThe admin has the following privileges:")
        for i, privilege in enumerate(self.privileges):
            print(f"{i + 1}. {privilege}")


class Admin(User):
    def __init__(self, first_name, last_name, age, gender, height, weight):
        super().__init__(first_name, last_name, age, gender, height, weight)
        self.privileges = Privileges()

# =================================================================================================================
# PAGE 312
# a.
from random import randint


class Die:
    """A class representing a single die."""

    def __init__(self, sides=6):
        """Initialize the die with a default of 6 sides."""
        self.sides = sides

    def roll_die(self):
        """Return a random number between 1 and the number of sides."""
        return randint(1, self.sides)


die_6 = Die()
print("Rolling a 6-sided die 10 times:")
results = []
for roll_num in range(10):
    result = die_6.roll_die()
    results.append(result)
print(results)


die_10 = Die(10)
print("\nRolling a 10-sided die 10 times:")
results = []
for roll_num in range(10):
    result = die_10.roll_die()
    results.append(result)
print(results)


die_20 = Die(20)
print("\nRolling a 20-sided die 10 times:")
results = []
for roll_num in range(10):
    result = die_20.roll_die()
    results.append(result)
print(results)

# b.
from random import sample
lottery_pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'A', 'B', 'C', 'D', 'E']

winning_ticket = sample(lottery_pool, k=4)
print("Winning ticket numbers/letters")
print(winning_ticket)

print(f"\nAny ticket matching these four items {winning_ticket} wins a prize!")

# c.
from random import sample

lottery_pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'A', 'B', 'C', 'D', 'E']

my_ticket = [6, 2, 'B', 9]

print(f"My ticket: {my_ticket}")

tries = 0
won = False

while not won:
    current_draw = sample(lottery_pool, k=4)
    tries += 1

    if set(current_draw) == set(my_ticket):
        won = True

print(f"\nIt took you {tries} tries to win with the ticket {my_ticket}.")