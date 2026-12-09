"""
    装饰器参数问题
"""

def outer_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add(a, b, c):
    print(a, b, c)
    print("添加数据成功")
    return "SUCCESS"


print(add(1, 3, 4))

print("_" * 100)

@outer_dec
def remove():
    print("执行删除操作")
    return "SUCCESS"


print(remove())

