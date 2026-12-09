"""
    带参数的装饰器
    必须有三层嵌套函数
        最外层 用于接收装饰器参数
        中间层 终于接收被装饰的函数
        最内层 装饰函数

    需求：实际工作中我们的日志是日志等级的  比如  INFO ERROR WARN
    在装饰器中我们可以支持用户传入日志等级 (模拟操作 实际工作不需要人为传入)
"""
import datetime as dt

def log_dec(level):
    def acc_func(func):
        def wrapper(*args, **kwargs):
            print(f"【日志等级{level}】:{dt.datetime.now()} {func.__name__}执行了")
            result = func(*args, **kwargs)
            print(f"【日志等级{level}】:{dt.datetime.now()} {func.__name__}执行完毕")
            return result
        return wrapper
    return acc_func


@log_dec(level="ERROR")
def add():
    print("执行添加操作")
    return "SUCCESS"


add()



