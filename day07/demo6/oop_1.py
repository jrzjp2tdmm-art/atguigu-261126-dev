"""
    单继承下的  MRO Method Resolution Order  机制
    当存在继承关系 我们调用某一个方法 先从子类找 找到则直接调用 找不到从父类中查找
    直到找到为止
"""


class Animal:
    # def __str__(self):
    #     return "Animal类中的__str__函数"
    pass


class Pet(Animal):
    # def __str__(self):
    #     return "Pet类中的__str__函数"
    pass


class Dog(Pet):
    # def __str__(self):
    #     return "Dog类中的__str__函数"
    pass


d1 = Dog()
print(d1)
