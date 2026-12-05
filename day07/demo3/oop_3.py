"""
    静态方法：可以直接访问类相关的内容(类变量 类方法 ， 和静态方法 ) 不能直接访问实例相关的 必须先创建对象
    与类方法的区别：类方法自带一个类参数 cls  而静态方法没有
"""

class Person:

    class_variable = "类变量"

    def __init__(self, name):
        self.name = name

    def instance_method1(self):
        print("实例函数instance_method1")

    def instance_method2(self):
        print("实例函数instance_method2")

    @classmethod
    def class_method1(cls: type):
        print("类中的类方法1")

    @classmethod
    def class_method2(cls):
        print("类中的类方法2")

    @staticmethod
    def static_method1():
        Person.static_method2()
        Person.class_method1()
        print(Person.class_variable)
        p1 = Person("赵四")
        print(p1.name)
        print("类中的静态方法1")

    @staticmethod
    def static_method2():
        print("类中的静态方法1")


Person.static_method1()
