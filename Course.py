class Course:
    def __init__(self, course_code, course_title, credit_hrs):
        self.course_code = course_code
        self.course_title = course_title  
        self.credit_hrs = credit_hrs

    def enrollment(self):
        return f"{self.course_code}: {self.course_title} ({self.credit_hrs} credits)"