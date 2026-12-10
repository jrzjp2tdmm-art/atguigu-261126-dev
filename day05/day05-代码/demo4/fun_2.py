"""
    可变长参数 表示可以接收0个或者多个实参

    kw keyword args  arguments
"""

def fun1(*args):
    print("fun1函数开始执行")
    print(args)
    print("fun1函数执行完毕")

fun1()
fun1(1)
fun1(1,2,3,4)

def fun2(**kwargs):
    print(kwargs)

fun2()
fun2(a = 1)
fun2(a = 1,b = 2)
fun2(a = 1,b = 2,c = 3)
fun2(a = 1,b = 2,c = 3,d = 4)

# 可变长参数 必须定义在形参列表的末尾
def fun3(a,b,*args):
    print(a)
    print(args)
    print(b)


fun3(1,2,3,4,5,6)

# 位置参数的可变长参数 和 关键字参数的可变长参数 可以同时存在 但是每一种只能存在一个
# def fun4(*args1,*args2):
#     print(args1)
#     print(args2)

def fun5(*args,**kwargs):
    print(args)
    print(kwargs)



fun5()
fun5(1,2,3,4,a = 1,b = 2,c = 3,d = 4)










