"""
    多继承下的MRO
    Python是支持多继承的 即一个类支持拥有多个平级的父类
"""

class Person:
    def __str__(self):
        return "Person类中的__str__"
    pass

class YellowPerson(Person):
    # def __str__(self):
    #     return "YellowPerson类中的__str__"
    pass

class BlackRack(Person):
    def __str__(self):
        return "BlackRack类中的__str__"

class WhiteRace(Person):
    def __str__(self):
        return "WhiteRace类中的__str__"

class Chines(Person):
    # def __str__(self):
    #     return "Chines类中的__str__"
    pass

class Student(Chines, YellowPerson):
    # def __str__(self):
    #     return "Student类中的__str__"
    pass

s1 = Student()
print(s1)



