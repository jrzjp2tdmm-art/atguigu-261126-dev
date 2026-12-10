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
        return self.__name

    @name.setter
    def name(self,name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            print("年龄范围不合法，使用默认值18")
            self.__age = 18

    @property
    def sex(self):
        return self.__sex

    @sex.setter
    def sex(self,sex):
        if sex == "男" or sex == "女":
            self.__sex = sex
        else:
            print("性别错误，使用默认值男")
            self.__sex = "男"


p1 = Person("赵四", 888, "abc")


print(p1.name)
print(p1.age)
print(p1.sex)


print("_" * 100)

p1.name = "大拿"
p1.age = 20
p1.sex = "女"

print(p1.name)
print(p1.age)
print(p1.sex)


