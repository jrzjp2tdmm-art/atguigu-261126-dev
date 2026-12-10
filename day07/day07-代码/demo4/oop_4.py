"""
    封装相关的两个装饰器
    @property    用于修饰获取属性值的方法
    @属性名.setter  用于修饰设置属性值的方法

    以上两个装饰器 修饰了对应的方法之后 可以使得此方法 以属性的方式进行访问
"""

class Test:
    @property
    def name(self):
        return "获取name属性的值"

    @name.setter
    def name(self,name):
        print(name , "name属性对应的setter函数执行了")


t1 = Test()
print(t1.name)

t1.name = "abc"


