"""
    根据倍率进行乘法计算
    通过闭包可以实现 倍率固定 同时又可以随时灵活的变化
    封装(隐藏)底层实现细节 简化调用过程 提高程序的扩展性
"""

def outer(rate):
    def inner(num):
        return num * rate
    return inner

get_inner = outer(2)

print(get_inner(3))
print(get_inner(4))
print(get_inner(5))
print(get_inner(6))

print("-" * 100)

get_inner1 = outer(3)
print(get_inner1(4))
print(get_inner1(5))
print(get_inner1(6))
