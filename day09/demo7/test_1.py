"""
    回顾我们之前查看模块 类 对象 对应的命名空间
        globals()
        类名.__dict__
        对象名.__dict__

    dir()函数用于列出指定的参数包含的内容 参数可以是模块 、类 、 对象

    强引用：普通的使用变量指向对象的方式
    软引用：通过函数将变量指向对象的方式


    总结：dir()函数可以列出不仅是本类的 也包含继承自父类的内容
    __dict__只包含本类 或者 当前对象 包含的内容


"""
import weakref

import day09.demo6.module_6 as m6

print(dir(m6))


import time

print(dir(time))

print("*" * 100)

l1 = [1,2,3,4,5]

print(dir(l1))

print("*" * 100)

t1 = (1,2,3,4,5)

print(dir(t1))

print("*" * 100)

class Person:
    home = "earth"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def run(self):
        print(self.name, "在跑步")


print(dir(Person))

print("*" * 100)

print(Person.__dict__)

p1 = Person("赵四" , 20)
p2 = p1
# 此时 p1 和  p2 都指向同一个Person对象 那么表示此对象的强引用计数为2

p3 = weakref.ref(p1) # 软引用
p4 = weakref.ref(p1) # # 软引用

print("*" * 100)

print(dir(p1))

print("*" * 100)

print(p1.__dict__)
















