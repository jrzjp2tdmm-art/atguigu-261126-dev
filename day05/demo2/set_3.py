"""
    集合常用函数
"""

print("--------------------------add()函数和update()函数----------------------------------")

set1 = {1,2,3,4}
set1.add(5)

set1.update({3,4,5,6})

print(set1)

set1.update([6,7,8])

print(set1)

print("--------------------------union()添加元素 会返回一个新的集合 ----------------------------------")
set1 = {1,2,3,4}

set2 = set1.union({5,6,7})

print(set1)
print(set2)

print("--------------------------remove()删除元素 不存在则报错 ----------------------------------")

set1 = {1,2,3,4}
# set1.remove(5) # KeyError: 5
# print(set1)


print("--------------------------discard()删除元素 不存在不会报错 ----------------------------------")

set1 = {1,2,3,4}
set1.discard(5) # 不会报错 且没有任何提示
print(set1)

print("--------------------------pop() 随机取出集合中的一个元素 ----------------------------------")
set1 = {1,2,3,4}

print(set1.pop()) # 因为集合中元素的顺序是无序 且不固定 后续元素的顺序还会发生变化   所以称之为随机获取

print("--------------------------clear()清空集合 ----------------------------------")

set1 = {1,2,3,4}
set1.clear()
print(set1)

print("--------------------------difference()求差集 ----------------------------------")


set1 = {1,2,3,4}
set2 = {2,3,4,5}
print(set1.difference(set2)) # {1}
print(set2.difference(set1)) # {5}

print(set1) # 原集合不变 {1, 2, 3, 4}
print(set2) # 原集合不变  {2, 3, 4, 5}

print("--------------------------difference_update()求差集 并且修改内容  ----------------------------------")
set1 = {1,2,3,4}
set2 = {2,3,4,5}

set1.difference_update(set2) #没有返回值 因为直接操作原集合

print(set1)
print(set2)

set2.difference_update(set1)

print(set2)

print("--------------------------intersection()求交集  ----------------------------------")

set1 = {1,2,3,4}
set2 = {2,3,4,5}

print(set1.intersection(set2)) # {2, 3, 4}
print(set2.intersection(set1)) # {2, 3, 4}

print(set1)
print(set2)

print("--------------------------交集 并集 差集  ----------------------------------")

set1 = {1,2,3,4}
set2 = {2,3,4,5}

print(set1 & set2)  # 交集  {2, 3, 4}

print(set1 | set2)  # 并集 {1, 2, 3, 4, 5}

print(set1 - set2) # {1}

print(set2 - set1) # {5}

print("--------------------------判断是否存在某种关系   ----------------------------------")

set1 = {1,2,3,4}
set2 = {2,3,4}

print(set1.isdisjoint(set2)) # False 没有交集为True 有交集位False


print(set1.issuperset(set2)) # True

print(set2.issubset(set1)) # True

print("--------------------------copy() 浅拷贝   ----------------------------------")
set1 = {1,2,3,4}

set2 = set1.copy()

print(set1)

print(set1 == set2)
print(set1 is set2)
print(id(set1) , id(set2))






