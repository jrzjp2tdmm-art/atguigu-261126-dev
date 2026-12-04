"""
    类变量  类属性
    直接书写在类中  在内存中只有一份  可以被当前类的所有对象共享
"""

class Person:
    # 类变量 类属性
    home = "earth"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    @classmethod
    def print(cls):
        print(cls.home)
        print("Person类中的类方法")


Person.print()



Person.home = "地球"


p1 = Person("赵四", 20)
print(p1.name)
print(p1.age)
print(p1.home)

p2 = Person("大拿", 22)
print(p2.name)
print(p2.age)
print(p2.home)

print(Person.home)