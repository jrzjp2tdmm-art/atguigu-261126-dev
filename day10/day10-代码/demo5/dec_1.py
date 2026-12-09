"""
    多层装饰器

    在实际工作中 我们的代码中通常要有日志记录这样的动作
    比如记录：时间(年月时时分秒) 函数调用了  参数是什么 返回值是什么 时间调用完毕了

"""

import datetime as dt


def outer_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add():
    print(f"{dt.datetime.now()}add函数执行了")
    print("添加数据成功")
    print(f"{dt.datetime.now()}add函数执行完毕")
    return "SUCCESS"


@outer_dec
def remove():
    print(f"{dt.datetime.now()}remove函数执行了")
    print("执行数据库删除操作")
    print(f"{dt.datetime.now()}remove函数执行挖鼻")

@outer_dec
def modify():
    print(f"{dt.datetime.now()}modify函数执行了")
    print("执行数据库修改操作")
    print(f"{dt.datetime.now()}modify函数执行完毕")

@outer_dec
def query():
    print(f"{dt.datetime.now()}query函数执行了")
    print("执行数据库查询操作")
    print(f"{dt.datetime.now()}query函数执行完毕")


add()
remove()
modify()
query()