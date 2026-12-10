"""
    return关键字各种写法
"""

def fun1(a:int):
    # if a % 2 == 0:
    #     return "偶数"
    # else:
    #     return "奇数"
    return "偶数" if a % 2 == 0 else "奇数"

def is_even(a : int):
    # if a % 2 == 0:
    #     return True
    # else:
    #     return False
    return a % 2 == 0

def is_even2(a:int):
    # if a % 2 == 0:
    #     return 0
    # else:
    #     return 1
    return a % 2


def fun2(a:int):
    if a % 2 == 0:
        return "偶数"
    return "奇数"

result = fun2(4)
print(result)