"""
    __slots__ 变量 特殊变量 用于限制类中可以存在哪些内容
    书写在__slots__变量中是内容可以存在 没有书写的不能存在
"""

class Person:
    __slots__ = ['name', 'age' , 'eat']

    pass

def eat_func():
    print("eat")

p1 = Person()
p1.name = "赵四"
p1.age = 20

print(p1.name)
print(p1.age)

p1.eat = eat_func
p1.eat()

# # 报错 AttributeError: 'Person' object has no attribute 'sex' and no __dict__ for setting new attributes
# p1.sex = "赵四"
