"""
    删除属性或者方法
"""

class Person:
    home = "earth"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"'{self.name}'{self.age}")

    def __str__(self):
        return f"Person (name='{self.name}' age={self.age})"


p1 = Person("赵四", 20)

print(p1)

del p1.name

# print(p1) # AttributeError: 'Person' object has no attribute 'name'

print(p1.__dict__)

print(Person.home)

del Person.home

# print(Person.home) # AttributeError: type object 'Person' has no attribute 'home'

# del Person.show   # 虽然属于实例级别的 但是书写在类中 依然要通过类删除

print("*******************删除show函数之前打印类的字典*************************")

print(Person.__dict__)

delattr(Person,"show")  # 和上方的效果

print("*******************删除show函数之后打印类的字典*************************")

print(Person.__dict__)