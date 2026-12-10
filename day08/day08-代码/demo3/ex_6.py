"""
    书写多个except处理多种异常的简化写法 (语法糖)

"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except (ValueError , ZeroDivisionError , Exception) as e:
    print(e)





print("程序结束")