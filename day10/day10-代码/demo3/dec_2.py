"""
    通过闭包的方式优化 dec_1 中的代码
"""


def conn_dec(func):
    def wrapper():
        print("开启数据库连接")
        func()
        print("关闭数据库连接")
    return wrapper


def add():
    print("执行数据库添加操作")


def remove():
    print("执行数据库删除操作")


def modify():
    print("执行数据库修改操作")

def query():
    print("执行数据库查询操作")

add_func = conn_dec(add)
add_func()
remove_func = conn_dec(remove)
remove_func()
modify_func = conn_dec(modify)
modify_func()
query_func = conn_dec(query)
query_func()

