"""
    逻辑运算符
    and 表示两个条件都成立 结果为True 有一个条件为False 则最终结果为False  语义：并且
    or 表示两个条件 至少成立一个  结果即为True  除非两个条件都不成立 结果为False
    not 取反

"""

x = True
y = False
print(x and y) #False

print(x or y) # True

print("*" * 100)


a = 10
b = 20
c = 30
print(a > b and b < c) # False
print(a > b > c) # False
print(a < b < c) # True


print("*" * 100)
# 如果第一个为False 直接返回第一个 否则返回第二个  这种属于短路操作
a1 = 0
b1 = 10
print(a1 and b1)

print([] and "abc")

print(10 and "abc")

print("" and True)

print("*" * 100)

print("abc" or False)

print("" or False)

print({} or "abc")

print("*" * 100)

print(not 0) # True
print(not True) # False
print(not False) # True
print(not 10) # False
print(not "abc") # False
print(not []) # True











