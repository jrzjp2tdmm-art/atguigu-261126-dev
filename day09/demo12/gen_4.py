"""
    生成器函数可以生成无限数据 而普通函数是不可以的
"""

def f1():
    i = 0
    while True:
        yield i
        i += 1

def f2():
    l1 = []
    i = 0
    while True:
        l1.append(i)
        i += 1