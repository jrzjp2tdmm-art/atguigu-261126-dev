"""
    try-except-else
    else在异常处理中 表示try结构内的代码 没有出现异常 则将执行的代码
"""
try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    result = num1 / num2
except (ValueError,ZeroDivisionError) as e:
    print(e)
else:
    print("{0} / {1} = {2}".format(num1, num2, result))


print("程序结束")