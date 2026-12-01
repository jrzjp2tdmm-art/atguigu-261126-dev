"""
    字典的创建和访问
"""

print("---------------------------字典的创建---------------------------")

d1 = {}
d2 = dict()
d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
d4 = dict([("name" , "赵四"),("age" , 20),("gender" , "男")])
d5 = dict(name = "赵四" , age = 20 , gender = "男")

print(d1)
print(d2)
print(d3)
print(d4)
print(d5)

print("---------------------------字典键是唯一的 值是可以重复---------------------------")

d6 = {"a" : "A" , "b" : "B" , "c" : "C","d" : "C"}
d6["a"] = "hello"
print(d6)






print("---------------------------字典的访问---------------------------")

d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
print(d3["name"])
print(d3["age"])
print(d3["gender"])
# print(d3["sex"]) # KeyError: 'sex'

# get函数如果访问不存在的key 不会报错  还可以执行默认值 当访问的键不存在 则返回默认值
print(d3.get("name","abc"))
print(d3.get("age"))
print(d3.get("gender"))
print(d3.get("sex"))
print(d3.get("sex","默认性别"))

print("---------------------------字典添加数据---------------------------")

d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
d3["address"] = "深圳"
d3["hobby"] = ["唱" , "跳" , "RAP" , "篮球"]
print(d3)

print("---------------------------字典修改数据---------------------------")

d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
d3["name"] = "大拿"
print(d3)

print("---------------------------字典成员判断---------------------------")

d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
print("name" in d3)
print("name" not in d3)
print("赵四" in d3) # 只能判断键 不能判断值


print("---------------------------长度---------------------------")

d3 = {"name" : "赵四" , "age" : 20 , "gender" : "男"}
print(len(d3))
