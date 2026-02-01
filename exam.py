# if temperature is greater than 30
#     it's a hot day 
# otherwise if it's less than 10
#     it's a cold day
# otherwise
#     it's neither hot nor cold     

# temperature = 30

# if temperature > 30:
#     print("It's a hot day ")
# else:
#     print("It's not a hot day ")


# if name is less than 3 characters long 
#     name must be at least 3 characters
# otherwise if it's more than 50 characters long
#     name can be a maximum of 50 characters
# otherwise
#     name looks good!  

# name = "J"

# if len(name) <3:
#     print("Name must be at least 3 characters")
# elif len (name)>50:
#     print("Name must be a maximum of 50 characters")    
# else:
#     print("Name looks good!")    

# weight = int(input("Weight:"))
# unit = input('(L)bs or (K)g:')
# if unit.upper () == "L":
#   converted =  weight * 0.45
#   print(f"You are {converted} kilos")
# else:
#   converted = weight / 0.45  
#   print(f"You are {converted} pounds")

# i = 1 
# while i <= 5:
#     print ('*' * i) 
#     i = i + 1
# print("Done")    

# secret_number = 9
# guess_count = 0
# guess_limit = 3
# while guess_count < guess_limit:
#     guess = int(input ('Guess:'))
#     guess_count += 1
#     if guess == secret_number:
#         print('You won')
#         break
# else:
#     print('Sorry, you failed')


# command = ""
# started = False
# while command.lower () != "quit":
#     command = input(">")
#     if command == "start": 
#         if started:
#             print("Car is already started !")
#         else:
#             started = True 
#             print("Car started ...")
        
#     elif command == "stop":
#         if not started:
#             print("Car is already stopped.")   
#         else:
#             started = False
#             print("Car stopped.")
            
#     elif command == "help":
#         print ("""
#         start - to start the car
#         stop - to stop the car 
#         quit - to quit               
#         """)
#     elif command == "quit":
#         break    
#     else:
#         print("Sorry , I don't understand that")
    

# for item in range (5, 10, 2):
#     print(item)

# prices = [10,20,30]   

# total = 0
# for price in prices:
#     total += price 
# print(f"Total: {total}")    

# for x in range (4):
#     for y in range (3):
#         print(f'({x},{y})')

# numbers = [5,2,5,2,2]
# for x_count in numbers:
#     output = ''
#     for count in range (x_count):
#         output += 'x'
#     print(output)

# numbers = [3,6,7,2,8,9,5]
# max = numbers [0]


# class Employee:

#     raise_amt = 1.04

#     def __init__(self, last , pay):
#         self.first = first
#         self.last = last
#         self.email = first + '.' + last + '@email.com'
#         self.pay = pay

#     def fullname (self):
#         return '{}{}'.format(self.first, self.last)

#     def apply_raise(self):
#         self.pay = int(self.pay * self.raise_amt)

# class Developer(Employee):
#     pass

# dev_1 = Employee ('Corey', 'Schafer', 50000)
# dev_2 = Employee ('Test', 'Employee', 60000)

# print(dev_1.email)
# print(dev_2.email)


# numbers = [3,6,2,8,10,4]
# max = numbers [0]
# for number in numbers:
#     if number > max:
#         max = number 
# print(max)

# [
#     1 2 3
#     4 5 6
#     7 8 9
    
# ]
# matrix = [
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# for row in matrix:
#     for item in row:
        # print(item)

# numbers = [3,3,6.7,7,2,8,10,4]
# uniques = []
# for number in numbers:
#     if number not in uniques:
#         uniques.append(number)
# print(uniques)        

# Name  :John
# Email :john@gmail.com
# Phone :1234

# customer = {
#     "name": "John Smith",
#     "age" : 30,
#     "is_verified": True
# }
# customer["birthdate"] = "Jan 1 1980"
# print((customer["birthdate"]))

# phone = input ("Phone:")
# digits_mapping = {
#     "1": "One",
#     "2": "Two",
#     "3": "Three",
#     "4": "Four"
# }
# output = ""
# for ch in phone:
#    output += digits_mapping.get(ch, "!") + " "
# print (output)



# def greet_user(first_name, last_name):
#     print (f'Hi {first_name} {last_name}!')
#     print ('Welcome aboard')

# print("Start")
# greet_user("John", last_name= "Smith")
# # calc_cost(total=50, shipping=5 ,discount= 0.1)
# print("Finish")

# item = input ("What item would you like to buy?:")
# price = float(input("What is the price?:"))
# quantity = int (input ("How many would you like?:"))

# total = price *  quantity
# print(f"You have bought {quantity} x {item}/s")
# print(f"Your total is £{total}")

# def square (number):
#     print(number * number)

# result = square (3)
# print (result)

# try:
#     age = int (input ('Age:'))
#     income = 2000
#     risk = income / age
#     print(age)
# except ZeroDivisionError:
#       print('Age cannot be 0')    
# except ValueError:
#         print('Invalid value')

