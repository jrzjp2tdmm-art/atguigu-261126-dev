"""
    类变量  类属性
    直接书写在类中  在内存中只有一份  可以被当前类的所有对象共享
"""


class Person:
    # 类变量 类属性
    home = "earth"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def print(cls):
        print(cls.home)
        print("Person类中的类方法")

    @staticmethod
    def info():
        print("Person类中的静态方法")


Person.print()

p1 = Person("赵四", 20)
p1.print()

Person.info() # 推荐调用方式
p1.info() # 不推荐这样调用


