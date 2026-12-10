"""
    return和break的区别

    只写return后边不加数据 此时return只表示结束函数
"""

def fun1():
    for i in range(10):
        if i == 5:
            break  # return 注意两者的区别
        print(i)

    print("函数结束")

fun1()