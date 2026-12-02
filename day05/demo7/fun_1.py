"""
    递归 recursion recursive

    递归主要特征：
        1.函数自己调自己
        2.必须有正确的出口(结束条件)


    递归：递进和回归 是将一个大的问题 拆分为若干个小的问题 随着小问题的逐个解决 大问题迎刃而解

    举例：
        赵四 刘能 大拿 小宝 富贵

    使用递归解决：1~5之和
    阶乘
    遍历文件 各种算法中 大量的使用递归  递归的效率通常比较高 比如在算法中 有递归的算法 时间复杂度 较低
"""


def f1():
    f1()


# f1() # RecursionError: maximum recursion depth exceeded


def get_sum_5():
    """
        此函数用于计算1~5之和
    :return:
    """
    return 5 + get_sum_4()


def get_sum_4():
    """
        此函数用于计算1~4之和
    :return:
    """
    return 4 + get_sum_3()  # 4 + 6


def get_sum_3():
    """
        此函数用于计算1~3之和
    :return:
    """
    return 3 + get_sum_2()  # 3 + 3


def get_sum_2():
    """
        此函数用于计算1~2之和
    :return:
    """
    return 2 + get_sum_1()  # 2 + 1


def get_sum_1():
    """
        此函数用于返回1
    :return:
    """
    return 1


print(get_sum_5())  # 属于打印函数的返回值


def get_sum(num: int):
    if num == 1:
        return 1
    return num + get_sum(num - 1)


print(get_sum(100))


def factorial(num: int):
    if num < 0:
        raise Exception("不能传入负数")  # 抛出异常 即后续代码不再执行
    if num == 1 or num == 0:
        return 1
    return num * factorial(num - 1)


print(factorial(0))
