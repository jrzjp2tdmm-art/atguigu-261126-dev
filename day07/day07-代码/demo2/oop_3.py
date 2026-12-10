"""
    添加普通方法
    每个类将默认存在__init__函数 在没有显式书写的情况下  __init__是无参的
"""
class Person:
    pass


def study():
    print("学习的函数……")


p1 = Person()

# 这里也属于添加属性 只不过这个属性指向一个函数对象
p1.study_func = study

p1.study_func()

print(p1.__dict__)



