"""
    需求：编写函数计算两个整数之和  在函数之外判断最终的和属于奇数还是偶数

    return表示结束函数 并且返回数据
    返回给谁？返回给调用者
    Python中每个函数都有返回值 如果没有显式声明 默认返回None
"""

def add(a : int,b : int):
    print(f"a与b之和为：{a + b}")


add(2,2)

if 4 % 2 == 0:
    print("偶数")
else:
    print("奇数")

print("-" *   100)

def addition(a : int,b: int):
    print(f"a与b之和为：{a + b}")
    result = a + b
    return result
    print()  # This code is unreachable 

my_sum = addition(22,2)

print("偶数" if my_sum % 2 == 0 else "奇数")

