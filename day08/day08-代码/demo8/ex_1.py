"""
    当Python提供的异常 不能满足我们的开发需求 我们就需要自定义异常了
    自定义异常的步骤
        编写类继承异常父类即可  可以根据需求细化具体属于哪个异常类的子类

    要求：异常类名
"""

class AgeError(ValueError):
    pass


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            raise AgeError("年龄不合法，必须在0~120之间")

p1 = Person("赵四" , 300)