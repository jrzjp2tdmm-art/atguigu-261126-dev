"""
    生成器可以按需获取值 而 普通函数无法做到

    比如我们要获取1~100w之前的数值
"""


def f1():
    l1 = []
    for i in range(1000000000):
        l1.append(i)
    return l1


def f2():
    for i in range(10000000):
        yield i


# print(f1())


gen_1 = f2()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))