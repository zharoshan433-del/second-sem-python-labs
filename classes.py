class Student():
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

student1 = Student("Alice", [85, 90, 78])
print("Name:", student1.name)
print("Grades:", student1.grades)
print("Average Grade:", student1.average())