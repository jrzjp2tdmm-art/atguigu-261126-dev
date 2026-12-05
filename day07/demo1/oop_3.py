"""
    回顾我们学过的特殊函数
    __init__ 对象创建将被自动执行
    __del__对象销毁将被自动执行
    __str__ 打印对象将自动执行
    __repr__ 打印对象将自动执行

    __getattribute__ 当我们访问一个属性将自动执行 属性拦截器
    表示如果要针对访问的某个属性做权限 限制等操作 可以书写在此函数中
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __getattribute__(self,property_name):
        print(f"访问了{property_name}属性")
        return super().__getattribute__(property_name) # 如果补调用父类的 属性将无法访问


s1 = Student("赵四",20)
print(s1.name)
print(s1.age)


