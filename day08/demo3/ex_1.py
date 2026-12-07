"""
    异常场景举例
"""

num1 = int(input("请输入一个被除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'

num2 = int(input("请输入一个除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'

print(num1 / num2) # 10 / 0 ZeroDivisionError: division by zero

print("程序结束")