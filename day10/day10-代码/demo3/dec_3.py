"""
    使用装饰器优化dec_2 中的代码
"""

def conn_dec(func):
    def wrapper():
        print("开启数据库连接")
        func()
        print("关闭数据库连接")
    return wrapper

@conn_dec # wrapper = conn_dec(add)
def add():
    print("执行数据库添加操作")

@conn_dec   # wrapper = conn_dec(remove)
def remove():
    print("执行数据库删除操作")

@conn_dec
def modify():  # wrapper = conn_dec(modify)
    print("执行数据库修改操作")

@conn_dec # wrapper = conn_dec(query)
def query():
    print("执行数据库查询操作")


add()
remove()
modify()
query()