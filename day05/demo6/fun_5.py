"""
    自定义的函数之间可以互相调用 书写函数名即可
    函数执行的顺序
    函数需要进栈(stack) 先进后出 FILO First In Last Out    堆(heap)
"""


def f2():
    print("f2函数开始执行2")
    print("f2函数执行完毕3")


def f1():
    print("f1函数开始执行1")
    f2()
    print("f1函数执行完毕4")


f1()