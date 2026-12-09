"""
    使用send函数优化斐波那契数列的打印
    可以指定从任意的位置开始打印 比如 用户传入10  那么后续为11 21 32 53 ……
"""


def fibo():
    a , b = 0, 1
    while True:
        result = yield a
        if result:
            a , b = result, result + 1
        else:
            a, b = b, a+b

gen_1 = fibo()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))

print(gen_1.send(10))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))