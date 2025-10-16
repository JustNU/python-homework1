import datetime
import math

# task 1
print("Running task 1")
class Book:
    def __init__(self, title, author, year):
        self.__title = title
        self.__author = author
        self.__year = year

    @property
    def title(self):
            return self.__title

    @property
    def author(self):
            return self.__author

    @property
    def year(self):
            return self.__year

    @year.setter
    def year(self, new_year):
            if 0 < new_year <= datetime.datetime.now().year:
                self.__year = new_year
            else:
                print(f"Year must be in range of 1 to current year! (Tried setting to {new_year})")

    def display_info(self):
        print(f"Title: {self.__title}, Author: {self.__author}, Year: {self.__year}")


book = Book("Book Title", "Book's Author", 2000)
book.display_info()

book.year = 2026

book.year = 0

book.year = 1000
book.display_info()
print("Finishing task 1\n")

# task 2
print("Running task 2")
class BankAccount:
    def __init__(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount >= 1:
            self.__balance += amount
            print(f"Deposit successful! (Current balance: {self.__balance})")
        else:
            print(f"Deposit amount must be a positive value! (Deposit amount was {amount})")

    def withdraw(self, amount):
        if amount < 0:
            amount = amount * -1

        if amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdraw successful! (Current balance: {self.__balance})")
        else:
            print(f"Cannot withdraw amount higher than balance! (Withdraw amount {amount})")

    def __del__(self):
        print(f"The account was closed. Remaining balance: {self.__balance}")

def temp_function1():
    bank_account = BankAccount(-1000)
    print(f"Current balance is: {bank_account.balance}")
    bank_account.deposit(100)
    bank_account.deposit(-100)
    bank_account.withdraw(300)
    bank_account.withdraw(50)
    bank_account.withdraw(-25)

temp_function1()
print("Finishing task 2\n")

# task 3
print("Running task 3")
class Car:
    def __init__(self, brand, model, max_speed):
        self.__brand = brand
        self.__model = model
        self.__speed = 0
        self.__max_speed = max_speed

    @property
    def speed(self):
        return self.__speed

    @speed.setter
    def speed(self, new_speed):
        if new_speed < 0:
            print(f"Speed must be positive! (New Speed was {new_speed})")
        elif new_speed > self.__max_speed :
            print(f"Speed must not be higher than max speed! (New Speed was {new_speed})")
        else:
            self.__speed = new_speed
            print(f"Speed was set to {new_speed}!")

    def accelerate(self, delta):
        if delta < 0:
            delta = delta * -1

        new_speed = self.__speed + delta

        if new_speed > self.__max_speed:
            self.__speed = self.__max_speed
        else:
            self.__speed = new_speed

        print(f"Accelerated! (Current speed is {self.__speed})")

    def brake(self):
        self.__speed = 0
        print(f"Brake applied! (Current speed is {self.__speed})")

car = Car("Brand", "Model", 100)
car.speed = 101
car.speed = -50
car.speed = 50
car.accelerate(-25)
car.accelerate(25)
car.accelerate(25)
car.brake()
print("Finishing task 3\n")

print("Running task 4")
class Student:
    def __init__(self, name):
        self.__name = name
        self.__grades = []

    def add_grade(self, grade):
        if  1 <= grade <= 5:
            self.__grades.append(grade)
            print(f"Grade added! (Current grades: {self.__grades})")
        else:
            print(f"Grade must be a value from 1 to 5! (Grade was {grade})")

    def average_grade(self):
        if len(self.__grades) > 0:
            return math.ceil(sum(self.__grades) / len(self.__grades))
        else:
            return 0

    def __str__(self):
        return f"Student: {self.__name}, Average Grade: {self.average_grade()}"

student = Student("Name")
print(student)
student.add_grade(0)
student.add_grade(-1)
student.add_grade(6)
student.add_grade(3)
student.add_grade(2)
student.add_grade(3)
print(student)
print("Finishing task 4\n")

print("Running task 5")
class Shape:
    def __init__(self, color):
        # if color is NOT a string, set it to basic empty string and notify user
        if not isinstance(color, str):
            self.__color = ""
            print(f"Color must be of type str! (Color was {color})")
        else:
            self.__color = color

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, new_color):
        # same idea as one in constructor
        if isinstance(new_color, str):
            self.__color = new_color
            print(f"Color was set to {new_color}")
        else:
            if not isinstance(self.__color, str):
                self.__color = ""
            print(f"Color must be of type str! (Color was {new_color})")

    def area(self):
        raise NotImplementedError

    def info(self):
        print(f"Color: {self.__color}, Area: {self.area()}")

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.__width = width
        self.__height = height

    def area(self):
        return self.__width * self.__height

shape1 = Shape(1)
shape1.color = "white"
print(shape1.color)

rectangle1 = Rectangle("Black", 2, 5)
rectangle1.info()
print("Finishing task 5")