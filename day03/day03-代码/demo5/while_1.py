"""
    while循环
    计算1~10之和

    任何循环都有四个必不可少的部分
        计数器初始化
        循环条件
        循环体
        计数器变化

    当前我们使用while循环处理的是 循环次数固定的情况
"""

get_sum = 0

i = 1 # 计数器初始化
while i <= 10:
    get_sum += i
    i += 1 # 在Java中可以书写为i++ Python中没有这种写法

print(f"1~10之和为：{get_sum}")

print("程序结束")