"""
    生成器 属于懒加载式的可暂停函数   在函数中 通过yield关键字来暂停函数
    并且将yield关键字后边的值返回  等我们再次执行函数 将从上次暂停的位置继续往下执行

    懒加载 LazyLoad 表示并不会一开始就开辟空间，加载数据 而是等待我们真正使用数据的时候 再临时开辟空间 加载数据
"""

# l1 = ArrayList()  # 创建一个长度为10的数组  后续改进 将原来的直接创建长度为10的数组 改为了 初始化长度为0的数组


def f1():
    print("f1函数第1语句输出语句")
    yield 1
    print("f1函数第2语句输出语句")
    yield 2
    print("f1函数第3语句输出语句")
    yield 3
    print("f1函数第4语句输出语句")
    yield 4
    print("f1函数第5语句输出语句")
    yield 5


gen_1 = f1() # 生成器函数 调用并不会直接执行 而是会得到一个生成器对象

print(type(gen_1))

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
# print(next(gen_1)) # StopIteration

# for item in gen_1:
#     print(item)








