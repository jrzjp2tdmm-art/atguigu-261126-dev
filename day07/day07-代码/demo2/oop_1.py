"""
    命名空间 本质是一个字典
    是以键值对的方式记录 模块 类 对象中包含了哪些信息
"""

class Student(object):

    home = "学校"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name}在吃饭")


a = 100

def f1():
    print("类之外的函数f1")


print("*********************************模块中包含的内容*********************************")

print(globals())

print("*********************************类中包含的内容*********************************")

print(Student.__dict__)

print("*********************************对象中包含的内容*********************************")

s1 = Student("赵四" , 20)

del s1.name

print(s1.__dict__)



