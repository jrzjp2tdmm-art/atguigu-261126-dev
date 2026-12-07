"""
    如果要书写多个except处理多种异常
    注意：先写子类 后写父类


"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except ValueError as e:
    print(e)
except ZeroDivisionError as e:
    print(e)
except Exception as e:
   print("except结构中捕获到了异常" , e)




print("程序结束")