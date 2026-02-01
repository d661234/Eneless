# def greet(name):
#     print("Hello",name)
#     print("How do you do?")

# greet("Jack")

# def add_numbers(n1, n2):
#     result = n1 + n2
#     return result

# number1 = 5.4
# number2 = 6.7
# result = add_numbers(number1, number2)    
# print("The sum is", result)
# marks = [55, 64, 75, 80, 34]
# length =len(marks)
# print("Length is", length)

# marks_sum = sum(marks)    
# print("The total marks you got is", marks_sum)


#function to find average marks
# def find_average_marks(marks):
#     sum_of_marks = sum(marks)
#     total_subjects = len(marks)
#     average_marks = sum_of_marks/total_subjects
#     return average_marks

# #calculate the grade and return it
# def compute_grade(average_marks):
#     if average_marks >= 80:
#         grade = "A"
#     elif average_marks >= 60:
#         grade = "B"     
#     elif average_marks >=50:
#         grade = "C"
#     else:
#         grade = "F"    
#     return grade
    
# marks = [99, 98, 100, 87, 65]
# average_marks = find_average_marks(marks)
# print("Your average marks is:", average_marks)

# grade =compute_grade(average_marks)
# print("Your grade is:", grade)

# def add_numbers(n1 = 100, n2 = 1000):
#     sum = n1 + n2
#     return sum

# result = add_numbers()
# print(result)

# def greet(name, message):
#     print("Hello",name)
#     print(message)

# greet("Jack," "What's going on ?")    
# greet(message= "Howdy?", name = "Jill")

def add_numbers(n1 , n2):
    result = n1 + n2
    return result

output = add_numbers (2, 5) 
print(output)    