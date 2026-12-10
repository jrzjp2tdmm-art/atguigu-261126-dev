"""
    字典的常用函数  和 操作
"""
print("----------------------------删除字典中的元素----------------------------------------")
d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

del d1["name"]

print(d1)

d1.clear()

print(d1)

del d1 #删除引用 后续字典将会被GC Garbage Collection  自动清理

# print(d1) # NameError: name 'd1' is not defined

print("----------------------------pop获取键值对 并且删除----------------------------------------")

d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

print(d1.pop("name"))

print(d1)

print(d1.pop("address","深圳")) # 如果键不存在会报错 KeyError 指定默认值 可以避免错误


print("----------------------------popitem获取最后插入键值对 并且删除  ----------------------------------------")

d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

print(d1.popitem())

print(d1)

print("----------------------------update 添加新的字典  ----------------------------------------")

d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

d2 = {"address" : "深圳" , "height" : 188.5}

d1.update(d2)

print(d1)
print(d2)


print("----------------------------setdefault 添加键值对    ----------------------------------------")


d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

print(d1.setdefault("hobby", "唱歌")) # 添加键值对  返回的是添加的值
print(d1)

print("----------------------------copy 复制字典    ----------------------------------------")

d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

d2 = d1.copy()

print(d1)
print(d2)

print(d1 == d2) # 比较的是值
print(d1 is d2) # 比较的是地址
print(id(d1),id(d2)) # id不同

print("----------------------------fromkeys 根据指定的键值对创建字典    ----------------------------------------")



d1 = {}
d2 = d1.fromkeys(["name" , "age" , "gender"], "默认数据")

print(d1)
print(d2)

