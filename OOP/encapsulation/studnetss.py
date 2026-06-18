## OOP student example - attributes are private

class Student():

    def __init__(self, fname, sname):
        # private attributes
        self.__first = fname
        self.__second = sname
        self.__courses = []

    def __str__(self):

        return self.__first + "" + self.__second
    
    def getfirst(self):
        return self.__first
    
    def getsecond(self):
        return self.__second
    

## main program

name1 = input("enter your first name: ")
name2 = input("enter your second name: ")
test = Student(name1, name2)
print("hello", test.getfirst(),"", test.getsecond())

for i in range(3):
    course = input("enter the course name: ")
    test.courses.append(course)

print("these are your courses")
print(test.__courses)
