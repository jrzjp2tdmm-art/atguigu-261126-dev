"""
    __repr__函数
    返回当前对象的字符串表示形式  并且可以根据这个字符串重新生成一个对象

    父类中的__str__函数 默认调用本类的 __repr__函数   在object类中
    __str__函数的实现 其实是通过调用__repr__函数实现的
    fallback 在__str__中继续调用__repr__属于回退思想

    总结：当我们输出一个对象 默认调用此对象对应的__str__函数  如果本类有则直接调用 如果没有则从父类调用
    而父类中的 __str__函数 默认调用本类中的__repr__函数  所以 再次先检查子类中是否书写了 __repr__函数
    如果子类书写了 则调用子类的 否则调用父类的
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # def __str__(self):
    #     # return f"Student(name = {self.name}, age = {self.age})" + super().__str__()
    #     return f"Student(name = {self.name}, age = {self.age})"

    def __repr__(self):
        return "子类中书写的__repr__函数"



s1 = Student("赵四",20)
print(s1)
print(s1.__str__())
print(s1.__repr__())