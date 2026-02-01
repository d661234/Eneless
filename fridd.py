# for i in range (5):
#     number = float(input("Enter a number: "))
#     if number < 0:
#         continue
#     print(number)

# can you create a program so that all items of the languages list are printed except Swift and C++  
# languages = ["Python", "Java", "C++", "Swift", "C++"]
# for lang in languages:
#     if lang == "Swift" or lang == "C++":
#         continue
#     print(lang)

# number = 5.5
# print(number)

# string = "hello"
# x = 1
# print(x.upper())

# class Dog:

#     def bark(self):
#         print("bark")

# d = Dog()
# d.bark()
# print(type(d))

# x = 0

# while True:
#     if x == 5:
#         break
#     print(x)
#     x += 1


# def student_info(*args, **kwargs):
#     print(args)
#     print(kwargs)

# courses = ['Math', 'Art']
# info = {'name': 'Jack', 'age':23}  

# student_info(*courses, **info)

# student_info('Math', 'Art', name = 'Jack', age = 23)  
   


# Number of days per month. First value placeholder for indexing purposes.
# month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# def is_leap(year):
#     """ Return True for leap years, False for non-leap years."""

#     return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

# def days_in_month(year, month):
#     """ Return number of days in that month in that year."""

#     # year 2017
#     # month 2

#     if not 1 <= 1 or month <= 12:
#         return "Invalid Month"
   
#     if month == 2 and is_leap(year):
#         return 29
    
#     return month_days[month]

# print(days_in_month(2020, 2))

# print('Imported my_module...')

# test = 'Test String'

# def find_index(to_search, target):
#     '''Find the index of a value in a sequence'''
#     for i, value in enumerate(to_search):
#         if value == target:
#             return i  

#     return -1  

class Employee:
    def _init_(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

emp_1 = Employee()
emp_2 = Employee()

print(emp_1)    
print(emp_2)

emp_1.first ="Chris"
emp_1.last = "Evans"
emp_1.email = "Chris.evans@company.com"
emp_1.pay = 70000

emp_2.first = "Robert"
emp_2.last = "Downey"           
emp_2.email = "roby.down@company.com"
emp_2.pay = 1000000

print(emp_1.email)
print(emp_2.email)
