"""
    封装实现 Python标准写法

    Python中的封装 非必要不写

"""


class Person:
    def __init__(self, name, age, sex):
        self.name = name
        self.age = age
        self.sex = sex

    @property
    def name(self):
        return self.name  # 无穷递归

    @name.setter
    def name(self,name):
        self.__name = name



p1 = Person("赵四", 888, "abc")

print(p1.name)


