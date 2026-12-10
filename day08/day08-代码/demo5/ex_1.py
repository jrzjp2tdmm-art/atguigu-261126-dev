"""
    finally 关键字
    表示不管try结构是否出现了异常 以及 异常是否被except捕获到 都将执行的代码
    finally 不执行的唯一情况：在执行到finally之前 结束Python进程
    因为finally的特点：所以我们通常会将一些必要收尾操作 书写在finally中
    比如关闭各种资源 IO流资源  线程池资源 数据库连接池
"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    result = num1 / num2
    int([1,2,3])
except (ValueError, ZeroDivisionError) as e:
    print(e)
else:
    print("{0} / {1} = {2}".format(num1, num2, result))
finally:
    print("程序结束")
