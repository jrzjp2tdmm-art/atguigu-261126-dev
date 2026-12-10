"""
    nonlocal关键字
    nonlocal表示不使用默认局部作用域的变量 而是使用嵌套作用域的变量
    注意：使用nonlocal关键字必须有嵌套函数 否则不允许使用
"""


def outer():
    num = 100
    def inner():
        nonlocal num
        num = 200
        print("内层函数打印局部作用域是num取值：",num)
    inner()
    print("外层函数打印局部作用范围的num取值：",num)

outer()
