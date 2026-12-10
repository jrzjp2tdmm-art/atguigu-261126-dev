"""
    处理异常相关的关键字
    try  ： 用于将有可能出错的代码 书写在try结构中
    except ：用于捕获异常
        如果出现的异常和except指定的异常类型相同 则会被捕获 将执行except结构中的代码 然后再继续执行

    try不能使用 组合有以下几种
        try-except
        try-except-finally
        try-except-else
        try-finally

    直接输出对象 将调用此对象对应的 __str__魔法函数
    顶级父类中的默认实现 为 类型  + 地址值(十六进制)
    说明异常类对__str__魔法函数进行了重写
"""

try:
    num1 = int(input("请输入一个被除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'
    num2 = int(input("请输入一个除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'
    print(num1 / num2) # 10 / 0 ZeroDivisionError: division by zero
except ValueError as e:
   print("except结构中捕获到了异常" , e) # except结构中捕获到了异常 invalid literal for int() with base 10: 'abc'

print("程序结束")