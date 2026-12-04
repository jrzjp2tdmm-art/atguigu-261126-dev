"""
    global关键字

    global ： 表示显式说明 使用全局作用域的变量
"""

num = 100
def f1():
    global num
    num = 200
    print("函数内打印num取值：",num)

f1()
print("函数外打印num取值：",num)