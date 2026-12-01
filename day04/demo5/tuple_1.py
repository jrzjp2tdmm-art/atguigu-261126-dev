"""
    元组的创建和访问
    如果元组中只有一个元素 必须在末尾加上逗号   Python中对于逗号的使用
    比较灵活
"""

print("-------------------------元组创建方式-----------------------------")

t1 = (1, 2, 3, 44, 54, 23,)
print(t1)

t2 = (100,) # 如果元组中只有一个元素 必须在末尾加上逗号
print(t2)


l1 = [x for x in range(10)]
print(l1)

gen_1 = (x for x in range(10))
print(gen_1)# <generator object <genexpr> at 0x0000022BFAEB6D40>
t3 = tuple(gen_1) # 将生成器转换为元组对象
print(t3)

print("-------------------------元组访问 与列表一致-----------------------------")

t1 = (1, 2, 3, 44, 54, 23,)
print(t1[0],t1[1],t1[2],t1[3],t1[4],t1[5])
print(t1[-1],t1[-2],t1[-3],t1[-4],t1[-5],t1[-6])
# print(t1[6]) # IndexError: tuple index out of range
# print(t1[-7]) # IndexError: tuple index out of range

print(t1[1:4])
print(t1[1:])
print(t1[1:-1])
print(t1[::-1]) # 翻转元素的顺序

print("-------------------------元组加法-----------------------------")

t1 = (1,2,3,4,5)
t2 = (33,44,55)
print(t1 + t2)

print("-------------------------元组乘法-----------------------------")

t1 = (1,2,3,4,5)
print(t1 * 2)


print("-------------------------元组成员判断-----------------------------")

t1 = (1,2,3,4,5)
print(1 in t1)
print(2 not in t1)

print("-------------------------元组长度-----------------------------")
t1 = (1,2,3,4,5)
print(len(t1))


print("-------------------------max min sum 最大最小 求和-----------------------------")

t1 = (1,2,3,4,5)

print(max(t1))
print(min(t1))
print(sum(t1))


t1 = ("a" , "b" , "c")
# print(sum(t1)) # TypeError: unsupported operand type(s) for +: 'int' and 'str










