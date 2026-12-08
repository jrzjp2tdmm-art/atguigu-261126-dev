"""
    迭代器对象
    
     Iterator 属于此类类型 即表示属于迭代器对象
"""

from collections.abc import Iterator


print(isinstance("abc" , Iterator))
print(isinstance([1,2,3,4] , Iterator))
print(isinstance((1,2,3,4,5) , Iterator))
print(isinstance({1,2,3,4,5} , Iterator))
print(isinstance({1 : 1,2 : 2,3 : 3,4 : 4,5 : 5} , Iterator))


print("*" * 100)
print(isinstance(11 , Iterator))
print(isinstance(True , Iterator))
print(isinstance(None , Iterator))
print(isinstance(1.5 , Iterator))


print("*" * 100)

l1 = [x for x in range(10)]
print(l1)  # 列表对象


gen_1 = (x for x in range(10))
print(gen_1,type(gen_1)) # <generator object <genexpr> at 0x0000026CEEFD59C0> <class 'generator'>

#gen_1 属于生成器 而生成器属于迭代器
# 鸭子多态  
print(isinstance(gen_1 , Iterator))














