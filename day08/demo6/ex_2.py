"""
    结合封装使用raise关键字抛出异常
"""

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
            raise Exception("年龄不合法，必须在0~120之间")

try:
    p1 = Person("赵四" , 300)
except Exception as e:
    print(e)
finally:
    print("程序结束")
