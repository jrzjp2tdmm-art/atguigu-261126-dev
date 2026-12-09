"""
    closure 闭包
    闭包三要素：
        1.外层函数嵌套内层函数
        2.内层函数中引用外层函数中的变量
        3.在外层函数中将内层函数对象作为返回值返回

    闭包属于外层函数返回了一个有状态的内层函数
"""

def outer(a):
    def inner(c):
        print(a + c)
    return inner


get_inner1 = outer(1) # 这里将获取到一个有状态的内层函数 状态为外层函数的参数取值为a
print(type(get_inner1) , get_inner1)

get_inner1(2)
get_inner1(3)
get_inner1(4)
get_inner1(5)


print("-" * 100)

get_inner2 = outer(2)

get_inner2(3)
get_inner2(4)
get_inner2(5)
get_inner2(6)
get_inner2(7)

