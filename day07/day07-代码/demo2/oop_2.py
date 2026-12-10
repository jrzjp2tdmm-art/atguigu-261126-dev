"""
    动态添加属性
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    pass

s1 = Student("赵四" , 20)
s1.height = 188
s1.sex = "男"

print(s1.__dict__)

print("*" * 100)

s2 = Student("广坤" , 25)
print(s2.__dict__)