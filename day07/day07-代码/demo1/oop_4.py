"""
    __new__函数 当我们创建对象 首先被执行的函数

    对象创建的过程：
        1.先执行__new__函数创建对象 此时创建的是一个没有任何属性的对象
        2.将第1步创建好的对象 通过参数的方式传入到__init__函数中
        3.在__init__函数中给对象动态的添加属性 并且赋值(加工对象)

    在Python中 所有的类都属于 type类型 包括object
    在Java中所有的类都属于Class类型

    在Python中只有底层C语言有权限 有能力 开辟空间创建对象

"""

class Student:
    @classmethod
    def __new__(cls : type,*args,**kwargs) :
        print("__new__函数执行，完成创建对象")
        return super().__new__(cls) # 继续调用父类的__new__函数  如果不调用父类的 则无法创建对象


    def __init__(self,name,age):
        print("__init__函数执行，开始加工对象")
        self.name = name
        self.age = age

s1 = Student("赵四", 20)
print(s1.name,s1.age)