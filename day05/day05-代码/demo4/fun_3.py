"""
    默认值参数
"""


def fun1(a, b, c = True):
    print(a,b,c)

fun1(1,2)
fun1(1,2,False)
fun1(1,2,3)


def fun2(a, c,b = True,):
    print(a,b,c)

fun2(1,2)


def fun3(a,*args,c = True):
    print(a)
    print(args)
    print(c)


fun3(1,2,3,4)






