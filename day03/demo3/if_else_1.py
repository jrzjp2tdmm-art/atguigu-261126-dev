"""
    if-else结构  表示 如果 ……否则……
    else关键字不能单独使用  必须结合if关键字一起
"""


a = 10
b = 50
if a > b :
    print("条件成立")
else:
    print("不成立")

print("-" * 100)

age = input("请输入年龄\n")

if int(age) >= 18:
    print("恭喜你，成年了")
else:
    print("很遗憾，未成年")

print("程序结束")

