## day04

### 1. continue

**continue在循环中通常结合分支结构一起使用**

> continue 继续
> 作用于循环中 用于结束本次循环 继续开始下一次新的循环
>
> 需求：模拟跑步10圈 跑到第8圈  太累了  休息一圈 再继续

```python
"""
    continue 继续
    作用于循环中 用于结束本次循环 继续开始下一次新的循环

    需求：模拟跑步10圈 跑到第8圈  太累了  休息一圈 再继续

"""

for i in range(1,11):
    if i == 8:
        print("太累了，休息一圈")
        continue
        print("hello world")  # 不可达代码 因为上方的continue会提前结束本次循环 开始新的循环
    print(f"跑步第{i}圈")

print("-------------------------------------------------------")

result = 0

for i in range(1,11):
    if i % 2 != 0:
        continue
    result += i

print(result)

print("-------------------------------------------------------")

result = 0

for i in range(1,11):
    if i % 2 == 0:
        result += i

print(result)

print("程序结束")
```



### 2. break

**break在循环中通常结合分支结构一起使用**

> break 打破 折断
> 作用于循环中 用于结束(中断)循环 未执行完的循环次数 不再执行
>
> 需求：模拟跑步10圈 跑完第6圈 太累了 直接退出 回家

```python
"""
    break 打破 折断
    作用于循环中 用于结束(中断)循环 未执行完的循环次数 不再执行

    需求：模拟跑步10圈 跑完第6圈 太累了 直接退出 回家
"""


for i in range(1,11):
    print(f"跑步第{i}圈")
    if i == 6:
        print("太累了，退出比赛")
        break

print("程序结束")
```



### 3. else

```python
"""
    else关键字还可以书写在循环之后 表示循环正常执行完毕 将执行的代码

    如果else结构中的代码没有执行 说明循环提前结束(中断) 即在循环中使用了 break

"""

for i in range(1,11):
    if i == 8:
        print("太累了")
        break
    print(f"跑步第{i}圈")
else:
    print("恭喜你，完成比赛")


print("程序结束")


```

### 4. pass

> pass关键字 用于书写在暂时不需要编写代码的结构内  用于处理因为结构内没有编写代码 导致的代码错误

```python
"""
    pass关键字 用于书写在暂时不需要编写代码的结构内  用于处理因为结构内没有编写代码 导致的代码错误
"""

def func():
    pass

if None:
    pass

for i in range(10):
    pass

while True:
    break

print("程序结束")
```



### 5. 列表

#### 5.1 创建和元素访问

```python
"""
    list的创建和元素的访问

    元素：element 容器中的数据 称之为元素
"""

l1 = [1,22,23,43,45]

print(l1)

print(l1[0],l1[1],l1[2],l1[3],l1[4],sep="///")
print(l1[-1],l1[-2],l1[-3],l1[-4],l1[-5])

print("-" * 100)

l2 = l1[:] # 浅拷贝
print(l2)  # [1,22,23,43,45]

print(l2[1:3]) # [22, 23] 包括1下标 但是不包括3下标的元素
print(l2[2:]) # 从2下标获取到最后一个元素
print(l2[:3])  # 从0下标 获取到3下标 包括0不包括3
print(l2[2:-1])  # 从2下标开始 到最后一个 不包括最后一个
print(l2[::-1])

```



#### 5.2 列表操作

```python
"""
    列表的操作
"""

l1 = [1, 2, 3, 4, 5]

print("-------------------------append()函数 追加元素-------------------------------")

l1.append(100)
print(l1)

print("-------------------------insert()函数 插入元素-------------------------------")
l1.insert(0, 200)
print(l1)

l1.insert(1, "abc")
print(l1)

print("-------------------------列表加法 拼接操作-------------------------------")

l2 = [2, 33, 4]
l3 = ["a", 4, True]
print(l2 + l3)

l2 = [2, 33, 4]
l4 = [1, 2, 3]
print(l2 + l4)

print("-------------------------列表乘法 元素翻倍-------------------------------")

l2 = [2, 33, 4]
print(l2 * 2)
print(l2 * 3)

l3 = ["a" , "b" , "c"]
print(l3 * 2)

print("-------------------------通过下标修改元素-------------------------------")

l2 = [2, 33, 4]
l2[0] = 666
print(l2)

print("-------------------------通过切片修改元素-------------------------------")

l5 = [1 , 2 , 3 , 4 , 5]

l5[1:3] = [999] #   999  TypeError: must assign iterable to extended slice

print(l5)

l6 = [1 , 2 , 3 , 4 , 5]
l6[1:4] = ["a" , False , None , 2.5]
print(l6)

print("-------------------------最大值 最小值 求和操作-------------------------------")

l7 = [1 , 2 , 3 , 4 , 5]

print(max(l7))
print(min(l7))
print(sum(l7))

l8 = ["1" , "2" , "0" , "3" , "5" , "A" , "a" , "中"]   # TypeError: '>' not supported between instances of 'str' and 'int'

print(max(l8))
print(min(l8))
# print(sum(l8))  # TypeError: unsupported operand type(s) for +: 'int' and 'str' 不能求和

```



#### 5.3 列表的遍历

```python
"""
    遍历：逐一对元素进行访问
    subclass 子类
    substr 子串
    sublist 子列表
"""

l1 = [11, 2, 33, 44, 5, 666]

print("****************************第一种遍历方式************************************")

for item in l1:
    print(item)

print("****************************第二种遍历方式************************************")

print(f"列表长度{len(l1)}")

for i in range(len(l1)):
    print(i, l1[i], sep="下标元素为：")

print("****************************第三种遍历方式enumerate()函数************************************")

for i, item in enumerate(l1):
    print(i, item)

print("****************************嵌套列表遍历************************************")

l2 = [[1, 2, 3], [44], [43, 32, 54, 55], [11, 22]]
for sub_list in l2:
    for item in sub_list:
        print(item, end="\t")
    print()

```

#### 5.4 删除元素

```python
"""
    删除列表中的元素
"""

l1 = [1 ,2 , 3 , 4, 66]

del l1[0]

print(l1) # [2, 3, 4, 66]

l2 = [[1, 2, 3], [44], [43, 32, 54, 55], [11, 22]]

del l2[2]

print(l2) # [[1, 2, 3], [44], [11, 22]]


```

#### 5.5 列表推导式

```python
"""
    列表推导式  一种简便的创建列表的方式
"""

print("-----------------------------列表推导式------------------------------")

l1 = [x for x in range(5)]

print(l1)

l2 = [x**2 for x in range(5)]
print(l2)

print("------------------------------列表推导式加条件-----------------------------")

l3 = [x for x in range(11) if x % 2 == 0]
print(l3)


l4 = [x**2 for x in range(11) if x % 2 == 0]
print(l4)

print("------------------------------从现有列表中进行推导-----------------------------")

l5 = [11 , 22 , 3 , 4 , 55]
l6 = [x for x in l5]
print(l6)


l7 = [x**2 for x in l5]
print(l7)

l8 = [x**2 for x in l5 if x % 2 != 0]
print(l8)

print("------------------------------多个列表进行推导-----------------------------")


ll1 = [1 , 2 , 3 , 4 , 5 ]
ll2 = ["a" , "b" , "c" , "d" , "e" , "f" ]

ll3 = [(i , j ) for i in ll1 for j in ll2]

print(ll3) # 笛卡尔积
```

#### 5.6 常用函数

```python
print("------------------------------zip函数-----------------------------")


# 如果两个列表长度不一致 以最短的为主
ll1 = [1 , 2 , 3 , 4  ]
ll2 = ["a" , "b" , "c" , "d" , "e"  ]

result = zip(ll1, ll2)

print(result)
print(list(result))

for i , j in zip(ll1, ll2):
    print(i, j)

print("------------------------------extend函数 扁平化处理-----------------------------")

l_1 = [1, 2, 3]
l_1.append(4)
print(l_1)

l_1.append([55,66,77])
print(l_1)


l_1.extend([9 , 10 , 11])
print(l_1)


print("------------------------------list.sort()排序-----------------------------")

l5 = [11 , 22 , 3 , 4 , 55]

list.sort(l5,reverse=True)  # 默认为升序 加入 reverse=True参数 表示降序

print(l5)

print("------------------------------sorted()排序-----------------------------")

l6 = [11 , 22 , 3 , 4 , 55]

new_l6 = sorted(l6,reverse=True) # 默认为升序 加入 reverse=True参数 表示降序

print(l6)
print(new_l6)

print("------------------------------clear()清除元素-----------------------------")

l7 = [11 , 22 , 3 , 4 , 55]
l7.clear() # 清除元素
print(l7)

print("------------------------------max()  min()  sum() 最大、最小和求和-----------------------------")

l7 = [11 , 22 , 3 , 4 , 55]
print(max(l7))
print(min(l7))
print(sum(l7))

print("------------------------------列表名.count() 返回指定元素的数量-----------------------------")

l7 = [11 , 22 , 3 ,3 , 3, 3,  4 , 55]
print(l7.count(3))

print("------------------------------列表名.reverse() 翻转列表-----------------------------")

l7 = [11 , 22 , 3 ,3 , 3, 3,  4 , 55]
l7.reverse()
print(l7)

print("------------------------------列表名.index() 返回指定元素第一次出现的位置-----------------------------")


l7 = [11 , 22 ,44, 3 ,3 , 3, 3,  4 , 55]
print(l7.index(3))
# print(l7.index(9)) # ValueError: 9 is not in list


print("------------------------------remove() 删除指定的元素-----------------------------")

l7 = [11 , 22 ,44, 3 ,3 , 3, 3,  4 , 55]
l7.remove(3)
print(l7)

# l7.remove(9) # ValueError: list.remove(x): x not in list

print("------------------------------pop() 默认删除最后的元素-----------------------------")

l7 = [11 , 22 ,44, 3 ,3 , 3, 3,  4 , 55]
result = l7.pop() # 删除元素 并且返回给我们
print(result)
print(l7)
```



### 6. 字符串

#### 6.1 创建和访问

```python
print("-------------------------字符串访问----------------------------------")
s1 = "hello world"
print(s1)
print(s1[0],s1[1],s1[2],s1[3],s1[4],s1[5])
print(s1[-1],s1[-2],s1[-3],s1[-4],s1[-5],s1[-6])
print(s1[1:2])
print(s1[1:-1])
print(s1[1:])
print(s1[0:-2])
```

#### 6.2 常用函数

```python
"""
    字符串创建和使用
    prefix 前缀
    suffix 后缀
"""
print("----------------------------字符串相加  拼接-------------------------------")

s1 = "abc"
s2 = "ABC"
print(s1 + s2)

print("----------------------------字符串乘法-------------------------------")
s1 = "abc"
print(s1 * 2)
print(s1 * 3)

print("----------------------------字符串成员运算符-------------------------------")

s1 = "abc"
print("a" in s1)
print("b" not in s1)

print("----------------------------原始字符串-------------------------------")

s3 = "a\nb\nc"
print(s3)

print(repr(s3))

print(r"a\nb\nc")
print(R"a\nb\nc")

print("----------------------------replace替换字符串-------------------------------")

s4 = "abc abc abc"
print(s4.replace("a", "A"))
print(s4.replace("ab", "A"))
print(s4.replace("abc", "中国hello"))
print(s4.replace("a", "A" , 2))

print("----------------------------split分割字符串-------------------------------")

s5 = "a b c a b c a-b-c"
str_list = s5.split(" ")
print(str_list)

s5 = "a:b:c:a b c a-b-c"
print(s5.split(":"))
print(s5.split("a"))

print("----------------------------join拼接字符串-------------------------------")

l1 = ["www" , "atguigu" ,"com"]

print(".".join(l1))

print("----------------------------removeprefix删除前缀-------------------------------")

s6 = "abchelloworld"
print(s6.removeprefix("a"))
print(s6.removeprefix("ab"))
print(s6.removeprefix("abc"))

print("----------------------------removesuffix删除后缀-------------------------------")

s6 = "abchelloworld"
print(s6.removesuffix("d"))
print(s6.removesuffix("ld"))
print(s6.removesuffix("rld"))

print("----------------------------upper转换为大写-------------------------------")

s6 = "abchelloworld123中文"
print(s6.upper())

print("----------------------------lower转换为小写-------------------------------")


s7 = "ABCHELLOWORLD123中文"
print(s7.lower())

print("----------------------------capitalize将首字母大写 其余小写-------------------------------")

s7 = "ABCHELLOWORLD123中文"
print(s7.capitalize())


print("----------------------------title将每个单词首字母大写 其余小写-------------------------------")

s8 = "hello world"
print(s8.title())


print("----------------------------len获取字符串中字符的数量 -------------------------------")
s9 = "abc def"
print(len(s9))

print("----------------------------max  min  sum 获取最大、最小 字符 -------------------------------")

s10 = "abcABC你好"
print(max(s10))
print(min(s10))
# print(sum(s10)) # TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("----------------------------find查找某个字符串第一次出现的位置 不存在返回-1 -------------------------------")


s4 = "ABCabc abc abc"
print(s4.find("a"))
print(s4.find("ab"))
print(s4.find("abc"))
print(s4.find("x")) # -1 表示未找到 不存在

print("----------------------------index查找某个字符串第一次出现的位置 不存在则报错 -------------------------------")

s4 = "ABCabc abc abc"
print(s4.index("a"))
print(s4.index("ab"))
print(s4.index("abc"))
# print(s4.index("x")) # ValueError: substring not found

print("----------------------------count 查找子串出现的次数 -------------------------------")

s4 = "abc abc abc a"
print(s4.count("a"))
print(s4.count("ab"))
print(s4.count("abc"))

print("----------------------------startswith 判断字符串是否以指定的内容开头  -------------------------------")
s4 = "abc abc abc a"
print(s4.startswith("a"))
print(s4.startswith("ab"))
print(s4.startswith("abc"))
print(s4.startswith("xyz"))

print("----------------------------endswith 判断字符串是否以指定的内容结尾  -------------------------------")

s4 = "abc abc abc a"
print(s4.endswith("a"))
print(s4.endswith("ab"))
print(s4.endswith("abc"))
print(s4.endswith("xyz"))

print("----------------------------center 根据指定的宽度 居中字符串  -------------------------------")

s4 = "abc"
print(s4.center(20,"*"))


print("----------------------------isalnum 检查字符串是否非空且只包含字母(英文字母+汉字)和数字  -------------------------------")

s5 = "abc中文123%&"
print(s5.isalnum())

print("----------------------------isalpha 检查字符串是否非空且只包含字母(英文字母+汉字)  -------------------------------")

s5 = "abc中文123"
print(s5.isalpha())

print("----------------------------isascii 检查字符串是否只包含ASCII码  -------------------------------")
s5 = "abc123中"
print(s5.isascii())

print("----------------------------isdecimal 检查字符串是否只包含十进制数值   -------------------------------")
s6 = "12345²"
print(s6.isdecimal())

s7 = "0X4E2D"
print(s7.isdecimal())



print("----------------------------isdigit 检查字符串是否只包含数值   -------------------------------")
s6 = "12345²³"
print(s6.isdigit())

s7 = "0X4E2D"
print(s7.isdigit())
```

### 7. 元组

#### 7.1 元组的创建

```python
"""
    元组的创建和访问
    如果元组中只有一个元素 必须在末尾加上逗号   Python中对于逗号的使用
    比较灵活
"""

print("-------------------------元组创建方式-----------------------------")

t1 = (1, 2, 3, 44, 54, 23,)
print(t1)

t2 = (100,) # 如果元组中只有一个元素 必须在末尾加上逗号
print(t2)


l1 = [x for x in range(10)]
print(l1)

gen_1 = (x for x in range(10))
print(gen_1)# <generator object <genexpr> at 0x0000022BFAEB6D40>
t3 = tuple(gen_1) # 将生成器转换为元组对象
print(t3)

```



#### 7.2 常用方法

````python
print("-------------------------元组访问 与列表一致-----------------------------")

t1 = (1, 2, 3, 44, 54, 23,)
print(t1[0],t1[1],t1[2],t1[3],t1[4],t1[5])
print(t1[-1],t1[-2],t1[-3],t1[-4],t1[-5],t1[-6])
# print(t1[6]) # IndexError: tuple index out of range
# print(t1[-7]) # IndexError: tuple index out of range

print(t1[1:4])
print(t1[1:])
print(t1[1:-1])
print(t1[::-1]) # 翻转元素的顺序

print("-------------------------元组加法-----------------------------")

t1 = (1,2,3,4,5)
t2 = (33,44,55)
print(t1 + t2)

print("-------------------------元组乘法-----------------------------")

t1 = (1,2,3,4,5)
print(t1 * 2)


print("-------------------------元组成员判断-----------------------------")

t1 = (1,2,3,4,5)
print(1 in t1)
print(2 not in t1)

print("-------------------------元组长度-----------------------------")
t1 = (1,2,3,4,5)
print(len(t1))


print("-------------------------max min sum 最大最小 求和-----------------------------")

t1 = (1,2,3,4,5)

print(max(t1))
print(min(t1))
print(sum(t1))


t1 = ("a" , "b" , "c")
# print(sum(t1)) # TypeError: unsupported operand type(s) for +: 'int' and 'str



````

#### 7.3 元组的遍历方式

```python
"""
    遍历元组 方式和遍历列表一致
    三种
"""

t1 = (1,2,3,4,5)
for item in t1:
    print(item)

for i in range(len(t1)):
    print(i,t1[i],sep="元素的值为：")

for index,item in enumerate(t1):
    print(index,item)
```

#### 7.4 元组的不可变性

```python
"""
    回顾字符串不可变
"""
s1 = "abc"
s1 = s1 + "def"
print(s1)

t1 = (1,2,3)
t1 = t1 + (4,5,6)
print(t1)

t2 = (1,2,3,[22,33,44])
t2[3].append(55)
print(t2)
```

### 8. 字典

#### 8.1 字典的创建方式

```python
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



```

#### 8.2 基本操作

````python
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
````

#### 8.3 字典的遍历

```python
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




```

#### 8.3.1 为什么 `dict.keys()` 返回视图

Python 2 中，`dict.keys()` 返回列表；Python 3 中，它返回 `dict_keys` 视图，而不是一份独立的键列表。视图可直接用于遍历或成员判断，避免为所有键额外创建列表副本，因此能减少额外内存占用。

视图还有动态特性：原字典新增或删除条目后，视图会反映这些变化。如果需要固定快照，可以使用 `list(d.keys())`：

```python
d = {"a": 1, "b": 2}
keys_view = d.keys()
print(type(keys_view))  # <class 'dict_keys'>
print(keys_view)        # dict_keys(['a', 'b'])

d["c"] = 3
print(keys_view)        # dict_keys(['a', 'b', 'c'])

keys_snapshot = list(d.keys())
d["d"] = 4
print(keys_snapshot)    # ['a', 'b', 'c']，不会包含后来添加的键
```

不要在遍历视图时增删字典条目；这可能引发 `RuntimeError`，也可能导致遍历不完整。

#### 8.4 字典的常用函数

```python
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
```

