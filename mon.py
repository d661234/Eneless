# adjective1 = input("enter an adjective (description): ")
# noun1 = input("enter a noun (person, place, thing): ")
# adjective2 = input("enter an adjective(description): ")
# verb1 = input("enter a verb ending with 'ing'")
# adjective3 = input("enter an adjective (descrption):")

# print(f" today i went to a {adjective1} zoo.")
# print(f"in an exhibit, i saw a {noun1}")
# print(f"{noun1} was {adjective2} and {verb1}")
# print(f" i was {adjective3}!")

# friends = 0
# friends = friends + 1
# friends = friends -2
# friends-= 2
# print(friends)

# x = 3.14
# y = 4
# z = 5

# # result = round(x)

# # result = abs(y)
# result = pow(4, 3)
# result = max (x, y, z)

# print(result)

# import math

# a = float(input("enter side A:"))
# b = float(input("enter side B:"))

# c = math.sqrt(pow(a,2)+ pow(b,2))

# print(f"Side C = {c}")

# age = int(input("enter your age:"))

# if age>= 100:
#     print("you are too old to sign up")  
# elif age >=18:
#     print("you are now signed up")
# elif age <0:
#     print("you haven't been born yet!")   
# else:
#     print("you must be 18+ to sign up")    

# response= input("would you like food? (Y/N): ")  

# if response == "Y":
#     print("have some food!")
# else:
#     print("no food for you!")    

# name = input("enter your name:") 

# if name=="":
#     print("you did not type in your name!")
# else:
#     print(f" Hello {name}")    

# for_sale = True

# if for_sale:
#     print("this item is for sale")
# else:
#     print("this item is NOT for sale")    

# operator = input ("enter an operator (+ - * / ):")
# num1 = input ("enter the 1st number:")
# num2 = input("enter the 2nd number:")

# print(num1+num2)

# def new_func():
#     weight = input("enter your weight") 
#     unit = input("kilograms or pounds? (K or L):")

#     if unit=="K":
#         weight= weight * 2.205
#         unit = "lbs."
#     elif unit=="L":
#         weight = float(input("Enter weight: "))
#         weight=weight / 2.205
#         unit="kgs."
#     else:
#         print(f"{unit}was not valid")
#     return weight,unit

# weight, unit = new_func()

# print(f" your weight is:{round(weight)}{unit}")   
# 
     
# num = 6
# a = 6
# b = 7

# print("positive" if num > 0 else "negative")
# result = "even" if num % 2 == 0 else "odd"

# print(result)

# name = input("enter your full name:")

# result = len(name)
# result = name.find("")
# result = name.rfind("q")
# name = name.capitalize()

# print(result)

class Employee:

    raise_amount = 1.04

    def __init__(self, first, last , pay):
        self.first = first
        self.last = last
        self.email = first + "." + last + "@email.com"
        self.pay = pay

    def fullname(self):
        return '{} {}'. format(self.first, self.last)
    
    def apply_raise(self):
        self.pay = int(self.pay * self.raise_amount)

class Developer (Employee):
    raise_amount = 1.10   
    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay) 
        self.prog_lang = prog_lang

dev_1 = Developer('Divine', 'Dube', 50000, 'Python')
dev_2 = Developer('John', 'Doe', 60000, 'Java' )

print(dev_1.pay)
dev_1.apply_raise()
print(dev_1.pay)


# print(dev_1.email)
# print(dev_2.email)



