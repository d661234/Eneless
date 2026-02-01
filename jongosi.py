class Employee:
    pass

emp_1 = Employee()
emp_2 = Employee()

print (emp_1)
print (emp_2)

emp_1.first = "Corey"
emp_1.last = "Schafer"
emp_1.email = "Corey.Schafer@company.com"
emp_1.pay = 50000

emp_1.first = "Test"
emp_1.last = "User"
emp_1.email = "Test.User@company.com"
emp_1.pay = 60000

print(emp_1.email)
print(emp_2.email)














