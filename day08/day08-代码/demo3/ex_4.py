"""
    因为所有的异常类 都继承自Exception
    所以我们还可以直接在except关键字后 直接书写Exception
    用于处理所有的异常

    但是实际工作 不推荐这么做 因为这样的书写方法 代码可读性较差



"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except Exception as e:
   print("except结构中捕获到了异常" , e)



print("程序结束")