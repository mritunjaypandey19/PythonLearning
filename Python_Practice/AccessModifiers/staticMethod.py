class Student:
    def __init__(self, name, age, grade):
        self.name = name          # Public attribute
        self._age = age          # Protected attribute
        self.__grade = grade     # Private attribute
    @staticmethod
    def nameAge():
        print("Name: ",__name__)  
    
    def get_grade(self):
        print("Accessing instance method to get grade.")
        return "Grade: " + str(self.__grade)


# Creating an instance to access the method
student = Student("John", 18, "A")
print(student.get_grade())

print(student.nameAge())