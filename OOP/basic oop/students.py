class Student():
    def __init__(self, name):
        self.name = name
        self.email = ""
        self.courses = []
    
    def set_email(self, email):
        self.email = email
    
    def add_course(self, course):
        self.courses.append(course)

    def __str__(self):
        string = f"Name: {self.name}\nEmail: {self.email}\nCourses: {', '.join(self.courses)}"
        return string
        


Students = []
y = int(input("Enter number of students to add: "))
for i in range(y):
    x = input("Enter student name: ")
    student = Student(x)
    email = input("Enter student email: ")
    student.set_email(email)
    n = int(input("Enter number of courses: "))
    for j in range(n):
        course = input("Enter course name: ")
        student.add_course(course)
    Students.append(student)

for student in Students:
    print(student)
    print("-----")
    