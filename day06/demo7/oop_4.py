"""
    __del__()函数 特殊的魔法函数 在当前对象被垃圾回收将自动调用
"""


class Person:
    def __del__(self):
        print(f"当前对象被垃圾回收了，当前对象的id为{id(self)}")

p1 = Person()

p2 = p1

del p1

print("程序结束")