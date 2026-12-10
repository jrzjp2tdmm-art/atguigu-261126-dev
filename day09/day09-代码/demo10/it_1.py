"""
    哪些对象属于可迭代对象
    字符串 列表 元素 集合 字典

    Iterable 属于此类类型 即表示属于可迭代对象

"""
from collections.abc import Iterable


print(isinstance("abc" , Iterable))
print(isinstance([1,2,3,4] , Iterable))
print(isinstance((1,2,3,4,5) , Iterable))
print(isinstance({1,2,3,4,5} , Iterable))
# Key必须为不可变类型
print(isinstance({1 : 1,2 : 2,3 : 3,4 : 4,5 : 5} , Iterable))

# 以上为可迭代对象

# 以下类型不是可迭代对象
print("*" * 100)
print(isinstance(11 , Iterable))
print(isinstance(True , Iterable))
print(isinstance(None , Iterable))
print(isinstance(1.5 , Iterable))


# for i in 100: # TypeError: 'int' object is not iterable
#     print(i)

