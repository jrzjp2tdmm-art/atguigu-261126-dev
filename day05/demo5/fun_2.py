"""
    浅拷贝 外层是新创建的对象 内层继续复用原来的对象

"""

import copy as c

l1 = [1, 2, 3, [33, 44, 55]]

l2 = l1[:]

print(id(l1) , id(l2))
print(id(l1[0]), id(l2[0]))
print(id(l1[1]), id(l2[1]))
print(id(l1[2]), id(l2[2]))
print(id(l1[3]), id(l2[3]))

l2[3].append(666)

print(l1)
print(l2)


print("*" * 100)


l3 = [1, 2, 3, [33, 44, 55]]

l4 = l3.copy()

print(id(l3), id(l4))
print(id(l3[0]), id(l4[0]))
print(id(l3[1]), id(l4[1]))
print(id(l3[2]), id(l4[2]))
print(id(l3[3]), id(l4[3]))

print("*" * 100)

l5 = [1, [2, 3], [33, 44]]

l6 = c.copy(l5)

print(id(l5), id(l6))
print(id(l5[0]), id(l6[0]))
print(id(l5[1]), id(l6[1]))
print(id(l5[2]), id(l6[2]))

print(l5 is l6)
print(l5[0] is l6[0])
print(l5[1] is l6[1])
print(l5[2] is l6[2])


















