"""
    位置传参和关键字传参
    位置传参：即按照形参执行的位置顺序传入
    关键字传参：形参名=值,形参名=值

    位置传参和关键字传参混合使用：关键字传参必须书写在位置传参之后 否则报错
"""


def print_sign(count: int, sign: str):
    for i in range(count):
        print(sign, end="")
    print()


print("床前明月光")
print_sign(10, "%")

print("疑是地上霜")
print_sign(count=10, sign="$")

print("举头望明月")
print_sign(sign="&", count=11)

print("低头思故乡")
print_sign(10, sign="A")


def fun_1(a, b, c, d):
    print(a, b, c, d)


fun_1(1, 2, 3, 4)
fun_1(a=1, b=2, c=3, d=4)
fun_1(d=1, a=3, c=2, b=5)
fun_1(1,2,3 , d= 4)
fun_1(1,2,c = 3 , d= 4)
fun_1(1,b = 2,c = 3 , d= 4)
