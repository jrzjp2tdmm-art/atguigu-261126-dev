"""
    raise用于主动抛出异常  对应Java中的throw 关键字

    健壮性：
"""


def get_sum(a, b):
    if isinstance(a , (int,float)) and isinstance(b , (int,float)):
        return a + b
    raise TypeError("a或者b的类型不正确")


print(get_sum(1, 2))
print(get_sum(1.2, 2))
print(get_sum("abc", 2))
