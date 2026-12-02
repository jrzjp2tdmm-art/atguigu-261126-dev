"""
    深拷贝 唯一写法 copy.deepcopy()
     深拷贝 内外都是新创建的对象
"""

import copy

l1 = [[1], [2, 3], [33, 44, 55]]

l2 = copy.deepcopy(l1)

print(id(l1), id(l2))
print(id(l1[0]), id(l2[0]))
print(id(l1[1]), id(l2[1]))
print(id(l1[2]), id(l2[2]))


print("-" * 100)

l3 = [1,2,3,4]
l4 = copy.deepcopy(l3)

print(id(l3), id(l4))
print(id(l3[0]), id(l4[0]))
print(id(l3[1]), id(l4[1]))
print(id(l3[2]), id(l4[2]))
print(id(l3[3]), id(l4[3]))

print("-" * 100)

l5 = ["a" , "b" , "c" , "d"]
l6 = copy.deepcopy(l5)
print(id(l5), id(l6))
print(id(l5[0]), id(l6[0]))
print(id(l5[1]), id(l6[1]))
print(id(l5[2]), id(l6[2]))
print(id(l5[3]), id(l6[3]))




