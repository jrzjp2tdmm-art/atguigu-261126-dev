"""
    通过 "元组推导式" 创建出来的就属于生成器
"""
from collections.abc import Iterator, Iterable

gen_1 = (x for x in range(10))

print(gen_1) # __str__ 函数 <generator object <genexpr> at 0x0000015C78A05A80>
print(isinstance(gen_1,Iterator)) # True 生成器属于迭代器因为生成器也具备 iter和 next函数
print(isinstance(gen_1,Iterable)) # True   生成器也属于可迭代对象


for item in gen_1:
    print(item)





