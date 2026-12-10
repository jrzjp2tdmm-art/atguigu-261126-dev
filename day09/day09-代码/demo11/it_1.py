"""
    鸭子多态：一类事物只要具备了某种事物所必备的特征 就可以称之为属于某种事物
    而不会强制要求有对应的类继承关系


    举例：一个事物具备了鸭子的行为 会游泳  会下蛋 会抓小鱼吃 等等

    为什么生成器也叫迭代器：因为按照Python中的鸭子多态思想 凡是具备iter() 和 next()
     这两个函数的对象 都属于迭代器对象

     iter() 函数 用于返回当前迭代器对象本身 return  self
     next() 函数 用于获取下一个元素

"""
from collections.abc import Iterator

print(isinstance(11, int))
print(isinstance(1.2, float))

gen_1 = (x for x in range(10))

print(isinstance(gen_1, Iterator))

print("-" * 100)

l1 = [1, 3, 5, 7, 9]

it_1 = iter(l1) # 获取当前可迭代对象的迭代器对象

print(next(it_1))
print(next(it_1))
print(next(it_1))
print(next(it_1))
print(next(it_1))
# print(next(it_1)) # StopIteration

for x in l1:
    print(x)

print("-" * 100)

s1 = "abcd"

it_2 = iter(s1)

print(next(it_2))
print(next(it_2))
print(next(it_2))
print(next(it_2))
# print(next(it_2)) # StopIteration






