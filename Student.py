#Creating a class named Student
class Student:
    def __init__(self,name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def on_honor_roll(self):
        return self.grade >= 9

student1 = Student("John Doe", 16, 10)
student2 = Student("Jane Smith", 17, 8)
print(student1.on_honor_roll())
print(student2.on_honor_roll())