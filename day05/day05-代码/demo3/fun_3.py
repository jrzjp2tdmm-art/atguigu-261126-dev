"""
    函数的参数  函数声明与调用者之间传递的数据 称之为参数
        形参：形式参数 函数定义的时候声明的参数
        实参：函数调用的时候 实际传入的参数

    需求：通过参数优化诗句的打印 使用户可以灵活的控制符号的数量

    实参必须满足形参的数量要求

"""

def print_sign(count:int):  # count 属于形参
    for i in range(count):
        print("*" , end="")
    print()

print("床前明月光")
print_sign(10) #10 属于实参

print("疑是地上霜")
print_sign(8) # 8 属于实参

print("举头望明月")
print_sign(9) # 9 属于实参

print("低头思故乡")
print_sign(7) # 7 属性实参