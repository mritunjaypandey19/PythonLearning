class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def average(self):
            return sum(self.marks)/len(self.marks)
student1 = Student("Alice",[85,90,78])
print(f"Student Name: {student1.name}")
print(f"Average Marks: {student1.average()}")