"""
    lambda表达式 匿名函数 面向函数编程思想
    面向函数编程思想的编程语言代表 Haskell   Python引入了面向函数编程的思想
    使得Python的代码编写可以更加灵活 Python是支持 面向对象 面向过程 面向函数


    匿名函数：没有名字的函数 使用lambda关键字开头 后续紧接着书写 形参列表 和 函数体   只能写一条语句

    匿名函数存在的意义：用于简化代码的书写 通过调用其他函数 或者 只书写一条语句写法 提高开发效率
"""


def f1(a, b):
    print("f1函数执行……", a, b)


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mult(a, b):
    return a * b


def div(a, b):
    return a / b


def calc(a, b, oper_func):
    return oper_func(a, b)


print(calc(10, 20, add))
print(calc(10, 20, sub))
print(calc(10, 20, mult))
print(calc(10, 20, div))

print("*" * 100)

print(calc(10, 20, lambda c, d: c + d))

print(type(add))
print(type(lambda a , b : a + b))

