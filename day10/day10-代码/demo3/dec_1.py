"""
    decorator 装饰器
    回顾Python支持哪些编程思想
        OOP 面向对象
        POP 面向过程
        FP  面向函数
        AOP 面向切面  代理模式 代理思想
"""


def open_conn():
    print("开启数据库连接")


def close_conn():
    print("关闭数据库连接")


def add():
    open_conn()
    print("执行数据库添加操作")
    close_conn()


def remove():
    open_conn()
    print("执行数据库删除操作")
    close_conn()


def modify():
    open_conn()
    print("执行数据库修改操作")
    close_conn()


def query():
    open_conn()
    print("执行数据库查询操作")
    close_conn()


add()
remove()
modify()
query()