"""
    异常的传递机制
    如果在try-except结构存在嵌套关系  内层出现了异常 先由内层的except捕获处理
    如果捕获到了 则直接处理 如果捕获不到向外传递 直到处理完成 或者 嵌套层级结束
"""
try:
    try:
        try:
            print(10 / 0)
        except ZeroDivisionError  as e:
            print("最内层通过 ZeroDivisionError 来处理" , e)
    except TypeError as e:
        print("中间层通过TypeError来处理" , e)
except ValueError as e:
    print("最外层通过ValueError来处理", e)

print("程序结束")

