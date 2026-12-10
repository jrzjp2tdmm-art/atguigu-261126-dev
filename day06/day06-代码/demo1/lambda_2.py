"""
    lambda表达式各种常用方法
"""


l1 = [1,4,3,4,6,22,11,0]

l2 = sorted(l1,reverse=True)

print(l1)
print(l2)

print("*" * 100)

person_list = [
    {"name" : "Jack" , "age" : 20 , "address" : "深圳" , "sex" : "男"},
    {"name" : "Tom" , "age" : 22 , "address" : "深圳" , "sex" : "男"},
    {"name" : "Lily" , "age" : 25 , "address" : "深圳" , "sex" : "女"},
    {"name" : "Lucy" , "age" : 30 , "address" : "惠州" , "sex" : "女"},
    {"name" : "Rose" , "age" : 26 , "address" : "深圳" , "sex" : "女"},
]


sorted_person_list = sorted(person_list,key = lambda person : person["age"],reverse = True )

print(sorted_person_list)

print("*" * 100)


sorted_person_list = sorted(person_list,key = lambda person : person["name"] )

print(sorted_person_list)

print("*" * 100)

# map() 函数  用于做映射 将指定的内容 映射为新的内容
# 比如将所有人的名字改为大写形式

map_obj = map(lambda person : person["name"].upper(),person_list)

print(map_obj)

print(list(map_obj))

print("*" * 100)

# filter() 过滤 用于过滤数据
# 比如 查询性别为女的人员信息

filter_obj = filter(lambda person : person["sex"] == "女" ,person_list)

print(filter_obj)
print(list(filter_obj))


filter_obj = filter(lambda person : person["sex"] == "女" and person["address"] == "惠州" ,person_list)

print(filter_obj)
print(list(filter_obj))

print("*" * 100)

# reduce() 用于合并数据

from functools import reduce
# 如果没有指定初始值 则默认序列中的第一个元素作为 x的值 (初始值)
# 如果指定了初始值 则使用指定的值 赋值给x 作为初始值
result = reduce(lambda a , b : a + b ,[1,2,3,4,5],15)
print(result)


print("*" * 100)

# TypeError: 'int' object is not subscriptable
# int类型的对象不可通过下标访问  通过[]的方式
# result = reduce(lambda p1,p2 : p1["age"] + p2["age"],person_list)


result = reduce(lambda total_age,person : total_age + person["age"],person_list,0)

print(result)




