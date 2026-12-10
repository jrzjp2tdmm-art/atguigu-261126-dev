"""
    动态添加类方法和静态方法
"""

class Student:
    pass

@classmethod
def f1(cls):
    print("f1类方法")


@staticmethod
def f2():
    print("f2静态方法")

Student.f1_func = f1
Student.f1_func()

Student.f2_func = f2
Student.f2_func()

Student.home = "school"
print(Student.home)

print(Student.__dict__)




