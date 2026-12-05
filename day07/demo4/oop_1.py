"""
    封装 面向对象三大特征之一

    封装思想：将类内部的信息(属性) 隐藏起来 不让外部直接访问 而是通过提供好的方法 实现对属性访问

    赋值：setter函数
    取值：getter函数

    属性私有：隐藏起来
    方法公开：提供公开的方法用于属性的访问



"""

class Person:
    def __init__(self, name,age,sex):
        self.name = name
        self.age = age
        self.sex = sex


p1 = Person("abc" , -666,"你好")

print(p1.name)
print(p1.age)
print(p1.sex)