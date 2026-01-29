import pandas as pd 
import numpy as np 
class User:
    def __init__(self, name, password):
        self.name = name
        self._password = password  # encapsulation

    def set_password(self, new_password):
        self._password = new_password

    def check_password(self, password):
        return self._password == password

    def show_info(self):
        pass  # هتتعمل override في الـ child classes


class Student(User):
    def __init__(self, name, password, level):
        super().__init__(name, password)
        self.level = level

    def show_info(self):
        print(f"Student: {self.name} | Level: {self.level}")


class Instructor(User):
    def __init__(self, name, password, specialty):
        super().__init__(name, password)
        self.specialty = specialty

    def show_info(self):
        print(f"Instructor: {self.name} | Specialty: {self.specialty}")


# ===== Testing (output) =====
student = Student("Ali", "1234", "Beginner")
instructor = Instructor("Mona", "abcd", "Machine Learning")

student.show_info()
instructor.show_info()

print(student.check_password("1234"))
