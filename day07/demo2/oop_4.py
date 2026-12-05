"""
    添加实例方法

    types.MethodType(函数对象,实例对象)函数 分别指定绑定的函数  和 对象
"""

import types

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    pass
def study(self):
    print(f"学生的名字是{self.name}")
    print(f"学生的年龄是{self.age}")


s1 = Student("赵四", 20)

s1.study_func = types.MethodType(study,s1)

s1.study_func()

print(s1.__dict__)




