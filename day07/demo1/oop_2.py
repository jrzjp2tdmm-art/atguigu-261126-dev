"""
    __str__函数的作用 用于返回当前对象的字符串表示形式
    对字符串格式没有要求 以程序员可读性更强为主 不强制要求格式
    给人看的


    __repr__函数的作用 用于返回当前对象的字符串表示形式 对格式 有要求
    __repr__返回的字符串必须可以通过eval函数再次根据字符串生成一个对象
    给解释器看的 用于再反推生成对象

    ctrl + alt + V 生成变量接收表达式的值
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student对象(名字={self.name},年龄={self.age})"

    def __repr__(self):
        return f"Student(name='{self.name}',age={self.age})"



s1 = Student("赵四", 20)
print(s1)
print(eval("2 + 3"))

print("------------------------------------------------------")

stu_str = s1.__repr__()

print(stu_str)

s2 = eval(stu_str)

print(s2,type(s2))


print(s1 is s2)








