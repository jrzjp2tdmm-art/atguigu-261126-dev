"""
    斐波那契数列
    0 1 1 2 3 5 8 11 19 30 ……
"""


def fibo():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


gen_1 = fibo()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))