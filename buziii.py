# from Student import Student
# def main():
#     # create an instance of the Student class
#     student1 = Student("Alice Smith", "2000-05-15", "Sophomore", "123 Main St", "555-1234")
    
#     # calculate age
#     current_year = 2024
#     age = student1.calc_age(current_year)
#     print(f"{student1.name} is {age} years old.")
    
#     # calculate GPA
#     grades = [3.5, 4.0, 3.8, 3.9]
#     gpa = student1.calc_gpa(grades)
#     print(f"{student1.name}'s GPA is {gpa:.2f}.")
    
#     # register for a course
#     course_registration = student1.register_course("Introduction to Python")
#     print(course_registration)      

# if __name__ == "__main__":
#     main()

# web_mobile_application = "Web and Mobile Application Development"
# WMA = "WMA101"  + " - " + web_mobile_application + " - 3"
# from Course import Course

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = {}   # private dictionary (Encapsulation)

    # Setter: set grade
    
    def set_grade(self, subject, grade):
        if 0 <= grade <= 100:
            self.__grades[subject] = grade
        else:
            print("Invalid grade")

    # Getter: get grade
    
    def get_grade(self, subject):
        student.set_grade("Math", 85)
        return self.__grades.get(subject, "Subject not found")

    # Calculate CGPA
    
    def calculate_cgpa(self):
        if not self.__grades:
            return 0

        average = sum(self.__grades.values()) / len(self.__grades)
        cgpa = average / 10   # simple CGPA logic
        return round(cgpa, 2)

    # List of failed subjects
    
    def failed_subjects(self):
        return [subject for subject, grade in self.__grades.items() if grade < 50]

    # Academic status
