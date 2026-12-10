"""
    实例方法 ： 可以访问任何内容
    静态方法
    类方法
"""


class Person:

    class_variable = "类变量"

    def __init__(self, name):
        self.name = name

    def instance_method1(self):
        print(f"通过实例方法访问实例变量：{self.name}")
        print(f"通过实例方法访问类变量：{Person.class_variable}")
        print(f"通过实例方法访问类变量：{self.class_variable}")
        Person.class_method1()
        Person.static_method1()
        self.instance_method2()

    def instance_method2(self):
        print("实例函数instance_method2")

    @classmethod
    def class_method1(cls):
        print("类中的类方法1")

    @classmethod
    def class_method2(cls):
        print("类中的类方法2")

    @staticmethod
    def static_method1():
        print("类中的静态方法1")

    @staticmethod
    def static_method2():
        print("类中的静态方法1")


p1 = Person("赵四")
p1.instance_method1()