"""
    字典的遍历
    keys() 获取字典中所有的键
    values() 获取字典中所有的值
    items() 获取所有的键值对
"""

d1 = {"name" : "赵四" , "age" : 25 , "gender" : "男"}

print("------------------------遍历方式1 获取所有的键----------------------------------")

keys = d1.keys()

print(keys)

for key in keys:
    print(key,d1[key])


print("------------------------遍历方式2 获取所有的值----------------------------------")

values = d1.values()

print(values)

for value in values:
    print(value)

print("------------------------遍历方式3 获取所有的键值对----------------------------------")

items = d1.items()

print(items)

for key , value in items:
    print(key,value)



