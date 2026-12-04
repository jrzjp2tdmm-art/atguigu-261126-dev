"""
    __str__() 魔法函数  当我们输出一个对象 将自动调用此对象的__str__()魔法函数


    所有的类都默认继承自object类 而这类中定义了 __str__()魔法函数 如果某个子类中
    没有显式书写__str__() 则调用顶级父类中的
"""



class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def __str__(self):
        return f"Person(name={self.name},age={self.age}) "

    pass


p1 = Person("赵四" ,20)
print(p1)
# print(p1.__str__())