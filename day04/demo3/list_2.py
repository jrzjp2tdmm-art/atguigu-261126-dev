"""
    列表的操作
"""

l1 = [1, 2, 3, 4, 5]

print("-------------------------append()函数 追加元素-------------------------------")

l1.append(100)
print(l1)

print("-------------------------insert()函数 插入元素-------------------------------")
l1.insert(0, 200)
print(l1)

l1.insert(1, "abc")
print(l1)

print("-------------------------列表加法 拼接操作-------------------------------")

l2 = [2, 33, 4]
l3 = ["a", 4, True]
print(l2 + l3)

l2 = [2, 33, 4]
l4 = [1, 2, 3]
print(l2 + l4)

print("-------------------------列表乘法 元素翻倍-------------------------------")

l2 = [2, 33, 4]
print(l2 * 2)
print(l2 * 3)

l3 = ["a" , "b" , "c"]
print(l3 * 2)

print("-------------------------通过下标修改元素-------------------------------")

l2 = [2, 33, 4]
l2[0] = 666
print(l2)

print("-------------------------通过切片修改元素-------------------------------")

l5 = [1 , 2 , 3 , 4 , 5]

l5[1:3] = [999] #   999  TypeError: must assign iterable to extended slice

print(l5)

l6 = [1 , 2 , 3 , 4 , 5]
l6[1:4] = ["a" , False , None , 2.5]
print(l6)

print("-------------------------最大值 最小值 求和操作-------------------------------")

l7 = [1 , 2 , 3 , 4 , 5]

print(max(l7))
print(min(l7))
print(sum(l7))

l8 = ["1" , "2" , "0" , "3" , "5" , "A" , "a" , "中"]   # TypeError: '>' not supported between instances of 'str' and 'int'

print(max(l8))
print(min(l8))
# print(sum(l8))  # TypeError: unsupported operand type(s) for +: 'int' and 'str' 不能求和












