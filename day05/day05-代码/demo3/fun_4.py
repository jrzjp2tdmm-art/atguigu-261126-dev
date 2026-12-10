"""
    使用多个参数实现灵活的控制符号的数量 和 符号的类型
"""


class Student:
    def eat(self):
        pass
    pass

def print_stu(stu:Student):
    stu.eat()



def print_sign(count:int,sign:str):
    for i in range(count):
        print(sign,end="")
    print()



print("床前明月光")
print_sign(8,"^")

print("疑是地上霜")
print_sign(8,"#")

print("举头望明月")
print_sign(7,"$")

print("低头思故乡")
a = 6
b = "%"
print_sign(a,b)