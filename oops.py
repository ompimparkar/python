# # Create a class
# class person:

# # Constructor
#     def __init__(self, name, age):

# # store the value 
#         self.name = name
#         self.age = age

# # Create a method
#     def get_age(self):
#         return self.age    

# # Create an object
# p1=person("Atharv", 36)

# # Access the name
# p_name = p1.name
# print("name =",p_name)

# # Access the age
# p_age = p1.get_age()
# print("age =",p_age)





# # cricle 
# import math

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius

#     def calculate_area(self):
#         area = math.pi * self.radius * self.radius
#         return area

# radius = float(input("Enter the radius: "))

# c1 = Circle(radius)

# print("Area of Circle =", c1.calculate_area())




class Course_info:
    collegeName = "Saraswati"

    def __init__(self, course_name, number):
        self.course_name = course_name
        self.number = number

    def showInfo(self):
        print(f"My course is {self.course_name} of duration {self.number} years at {Course_info.collegeName}")


c1 = Course_info("CSE AIML", 4)

c1.showInfo()