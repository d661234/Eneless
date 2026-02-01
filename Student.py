# create a class named Student with name, date_of_birth, year, address, and phone_number attributes
class Student:
    def __init__(self, name, date_of_birth, year, address, phone_number):
        self.name = name
        self.date_of_birth = date_of_birth
        self.year = year
        self.address = address
        self.phone_number = phone_number
        
# attributes are calc_age, calc_gpa, and register_course methods   
    def calc_age(self, current_year):
        birth_year = int(self.date_of_birth.split('-')[0])
        return current_year - birth_year

    def calc_gpa(self, grades):
        if not grades:
            return 0.0
        return sum(grades) / len(grades)

    def register_course(self, course):
        return f"{self.name} has registered for the course: {course}"

