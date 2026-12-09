"""
    使用多个装饰器优化dec_1中的代码
    多层装饰器
    装饰顺序：从下往上
    执行顺序：从上往下
"""

import datetime as dt

def conn_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper

def log_dec(func):
    def wrapper(*args, **kwargs):
        print(f"时间：{dt.datetime.now()} ，{func.__name__}函数执行了")
        result = func(*args, **kwargs)
        print(f"时间：{dt.datetime.now()} ， {func.__name__}函数执行完毕")
        return result
    return wrapper

@log_dec
@conn_dec
def add():
    print("执行添加操作")
    return "SUCCESS"


add()


