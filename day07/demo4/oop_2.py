"""
    属性私有：隐藏起来
        方式1：在属性名之前加上一个下划线
        方式2：在属性名之前加上两个下划线 这种方式Python会将我们的属性名改变 _类名__属性名

    Python PEP8 开发规范 以单下户线开头的内容 表示私有的内容 不允许在程序直接访问

"""

class Person:
    def __init__(self, name,age,sex):
        self.name = name
        self._age = age
        self.__sex = sex


p1 = Person("abc" , -666,"你好")

print(p1.name)
print(p1._age)
print(p1._Person__sex)