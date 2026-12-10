"""
    如果代码中会存在多种异常 我们可以通过书写多个except结构的方式 处理多种异常
    except的数量没有限制
"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except ValueError as e:
   print("except结构中捕获到了异常" , e)
except ZeroDivisionError as e:
    print("except结构中捕获到了异常", e)


print("程序结束")