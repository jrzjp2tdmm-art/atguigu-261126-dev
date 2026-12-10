"""
    关于参数传递的内存细节

     深拷贝 浅拷贝 直接赋值 区别？
"""

def fun1(num):
    print("fun1函数中第一次打印id",id(num))
    num += 1
    print("fun1函数中第二次打印id",id(num))
    print(f"fun1函数中a的取值为：{num}") # 11

a = 10
print("a变量的id",id(a))
fun1(a)
print(a) # 10


print("*" * 100)

def fun2(nums : list):
    print("函数中第一次打印，nums:" , id(nums))
    nums.append(10)
    print("fun2函数中打印nums的取值：",nums)
    print("函数中第一次打印，nums:", id(nums))

l1 = [1,2,3]
print("l1:" ,id(l1))
fun2(l1)
print(l1)

