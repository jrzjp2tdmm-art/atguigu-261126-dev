"""
    装饰器的返回值问题
    原来的函数是有返回值的 所以我们在装饰的内层函数中应该继续接收返回值
    继续返回 不管原来的被装饰的函数是否有返回值
"""


def outer_dec(func):
    def wrapper():
        print("开启数据库连接")
        result = func()
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add():
    print("执行添加操作")
    return "add函数的返回值"

@outer_dec
def remove():
    print("执行删除操作")

print(add())

print(remove())