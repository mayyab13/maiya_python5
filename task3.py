class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return "I am a person"

class Student(Person):
    def info(self):
        return "I am a student"

p = Person("Neila")
s = Student("Madina")

print(p.info())
print(s.info())
