## day03

### 1. input()函数

> input()函数 用于接收用户输入的数据 接收到数据都是str类型

```python
"""
    input()函数 用于接收用户输入的数据 接收到数据都是str类型
"""


name = input("请输入你的名字\n")
print(f"你输入的名字是:{name}，{type(name)}")

age = input("请输入你的年龄\n")
print(f"你输入的年龄是{age},{type(age)},{1 + 2}")

height = input("请输入你的身高\n")
print(f"你输入的身高为{height}，{type(height)}")

# 在实际软件开发工作中  凡是以is开头的内容 表示为布尔类型的数据
is_happy = input("请输入你今天是否开心？True/False\n")
print(f"你输入的是否开心为：{is_happy}，{type(is_happy)}")

print("程序结束")



```

### 2. print()函数

```python
"""
    print()函数各种用法
"""

print("hello world",end = "+")
print("hello" , "world","a" , "b" , "c", sep="    *     ")
name = "赵四"
print(f"我的名字叫：{name}")

print("-----------------------------------------")
print("a",end="")
print("b",end="")
print("c",end="")

print()
print("-----------------------------------------")

int1 = 100
float1 = 3.1415926
print("a = %d , b = %f" % (int1,float1))
print("-----------------------------------------")

a = 100
b = 2.5
c = True
# 按照位置传入填充字符串    a = 2.5 , b = 100 , c = True
print("a = {} , b = {} , c = {}".format(b,a,c))

print("-----------------------------------------")

e =  200
f = 3.3
g = False

print("e = {1},f = {0} , g = {2}".format(e,f,g))

print("-----------------------------------------")

a1 = 100
b1 = 2.5
c1 = True

print("a1 = {b_1},b1 = {a_1},c1 = {c_1}".format(a_1 = a1,b_1 = b1,c_1 = c1))

f1 = 31415.956895
print("{:#>3,.3f}".format(f1))

print("-----------------------------------------")

w = "hello"
print("{0}的位置对应的是{0}".format(w)) # hello的位置对应的是hello
print("{{0}}的位置对应的是{0}".format(w)) #  {0}的位置对应的是hello


print("-----------------------------------------")

x = "a"
y = "b"
print(f"{x} , {y}")

print("-----------------------------------------")


print(f"{x = },{y = }")

print("-----------------------------------------")

print(f"{{x = }},{y = }")

print("程序结束")



```

### 3. 运算符

#### 3.1 算数运算符

```python
"""
    算数运算符
"""
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b) # 求余数 从10取3 直到取不尽为止
print(a ** b) # 幂运算

print("")
```



#### 3.2 赋值运算符

```python
"""
    赋值运算符
"""

a = 10
a += 5
print(a) # 15

a -= 3
print(a) # 12

a *= 4
print(a) # 48

a /= 2
print(a) # 24.0 float

b = 10
b //= 3
print(b) # 3

c = 10
c %= 3
print(c) # 1

d = 2
d **= 3
print(d)

print("----------------------------------------------")

get_sum = 2 + 3

get_result = get_sum > 4

print("----------------------------------------------")

x = 2 + 3 > 4
print(x)

print("----------------------------------------------")

print((y := 2 + 3) > 4)








```



#### 3.3 关系运算符

```python
"""
    关系运算符 最终的结果都是布尔类型 表示某种关系是否成立
"""

a = 10
b = 20
print(a == b) # False
print(a != b) # True
print(a > b) # False
print(a < b) # True
print(a >= b) # False
print(a <= b) # True
```



#### 3.4 逻辑运算符

```python
"""
    逻辑运算符
    and 表示两个条件都成立 结果为True 有一个条件为False 则最终结果为False  语义：并且
    or 表示两个条件 至少成立一个  结果即为True  除非两个条件都不成立 结果为False
    not 取反

"""

x = True
y = False
print(x and y) #False

print(x or y) # True

print("*" * 100)


a = 10
b = 20
c = 30
print(a > b and b < c) # False
print(a > b > c) # False
print(a < b < c) # True


print("*" * 100)
# 如果第一个为False 直接返回第一个 否则返回第二个  这种属于短路操作
a1 = 0
b1 = 10
print(a1 and b1)

print([] and "abc")

print(10 and "abc")

print("" and True)

print("*" * 100)

print("abc" or False)

print("" or False)

print({} or "abc")

print("*" * 100)

print(not 0) # True
print(not True) # False
print(not False) # True
print(not 10) # False
print(not "abc") # False
print(not []) # True

```



#### 3.5 位运算符

```python
"""
    位运算符 是直接操作二进制数的 运算效率是最高的
    但是注意 优先级是最低的
"""

# & | 都可以将1 理解为True 0 理解为False来 使用and 或者 or计算

# & 按位与
# 相同二进制位 当前位都位1 则结果为1 否则结果为0
print(15 & 26) # 10


# 相同二进制位 当前位至少其中一个为1  则结果为1 否则结果为0
print(15 | 26)# 31


# ^ 异或 相同二进制位 不同的为1 相同为 0
print(15 ^ 26) #21


print("_" * 100)

# << 左移 左移几位表示乘以2的几次方
print(1 << 1)
print(1 << 2)
print(1 << 3)
print(1 << 4)
print("_" * 100)

# >> 右移 右移几位 表示除以2的几次方
# 右移 高位空缺填充的问题
# 如果原来符号位为1 则空缺位填充1 否则填充0

print(16 >> 1)
print(16 >> 2)
print(16 >> 3)
print(16 >> 4)
print(16 >> 5)
print("_" * 100)

print(-20 >> 2)


# Python中是没有无符号右移的    >>>
# 无符号概念：即没有正负号 即表示只有正数 没有负数
# Java中的无符号右移的计算规则为：右移，不管最高位是0还是1 空缺位统一补0
# 之所以Python中没有>>>运算符 是因为Python中的int类型是没有范围限制的


```

#### 3.6 成员运算符

```python
"""
    成员运算符
"""

print("a" in ["a" , "b" , "c"])
print("a" not in ["a" , "b" , "c"])
```



#### 3.7 身份运算符

```python
"""
    身份运算符
"""


a = 10
b = 10
print(a is b) # True
print(a is not b) # False 
```

### 4. 运算符优先级(了解)

> 不需要记忆优先级的详细顺序
>
> 实际工作如果需要某一部分优先执行，推荐使用小括号包括即可。

![](img/运算符优先级.png)

### 5. 编码规范

* 缩进：要有合适的缩进，用于区分结构的边界
* 行长：一行代码不要超过80个字符
* 空行：不同的逻辑之间可以中间加入空行来提高可读性
* 分号：不要以分号结尾一行代码
* 源代码格式：UTF-8
* 不要在一行中书写多条语句



### 6. 分支结构

#### 6.1 基本的if结构

```python
"""
    基本if结构
    instance 实例 对象 创建对象的过程也称之为实例化
"""

a = 10
b = 5
if a < b:
    print("a大于b条件成立")

print("-" * 100)

age = input("请输入你的年龄\n")

if int(age) >= 18:
    print("成年了")

print("程序结束")



```

#### 6.2 if-else结构

````python
"""
    if-else结构  表示 如果 ……否则……
    else关键字不能单独使用  必须结合if关键字一起
"""


a = 10
b = 50
if a > b :
    print("条件成立")
else:
    print("不成立")

print("-" * 100)

age = input("请输入年龄\n")

if int(age) >= 18:
    print("恭喜你，成年了")
else:
    print("很遗憾，未成年")

print("程序结束")


````

#### 6.3 多重if结构

```python
"""
    多重if 可以通过elif书写多个条件 数量不限 根据需求书写即可
    多重if结构最后的else是可选的 根据需求是否书写
    elif 不能单独使用


    需求：根据用户输入的年龄判断年龄阶段
    大于50岁 老年人
    大于40岁 中年人
    大于30岁 青年人
    大于等于18岁 成年人
    其他：未成年

    当前我们使用多重if处理的是某个值处于连续区间的情况  这样的场景 条件书写必须是有序的
    升序或者降序 不能为乱序的

"""


age = int(input("请输入你的年龄\n"))
# 这里书写为乱序的 结果不符合预期
if age > 40 :
    print("中年人 ")
elif age > 50:
    print("老年人")
elif age >= 18:
    print("成年人")
elif age > 30:
    print("青年人")
else :
    print("未成年")



print("程序结束")
```

```python
"""
    如果使用多重if处理非连续区间的情况 那么条件的书写 没有顺序要求
    需求：根据学生的名次进行奖励
    第一名 奖励欧洲1日游
    第二名 奖励笔记本一本
    第三名 奖励苹果4袋
    第四名 口头表扬一次
"""

num = int(input("请输入你的名次"))
if num == 2:
    print("奖励笔记本一本")
elif num == 1:
    print("奖励欧洲1日游 ")
elif num == 4:
    print("口头表扬一次")
elif num == 3:
    print("奖励苹果4袋 ")


print("程序结束")
```

#### 6.4 嵌套if结构

```python
"""
    嵌套if结构  格式正确的情况下 支持任意组合  没有层数限制 但是通常不超过三层
    需求：学校举行百米跑步比赛 如果跑步时间小于13秒 可以进入决赛 然后根据性别分别进入男子或者 女子组
"""

time = float(input("请输入你的跑步时间\n"))

if time < 13:
    sex = input("请输入你的性别\n")
    # 接下来要进行分组
    # 判断性别
    if sex == "男":
        print("恭喜你进入男子组决赛")
    elif sex == "女":
        print("恭喜你进入女子组决赛")
    else:
        print("性别有误")
else:
    print("很遗憾被淘汰了，继续加油")

print("程序结束")
```

#### 6.5 match-case结构

```python
"""
    如果使用match-case处理

    需求：根据学生的名次进行奖励
    第一名 奖励欧洲1日游
    第二名 奖励笔记本一本
    第三名 奖励苹果4袋
    第四名 口头表扬一次
"""

num = input("请输入你的名次\n")

match num:
    case "2":
        print("奖励笔记本一本 ")
    case "1":
        print("奖励欧洲1日游")
    case "4":
        print("口头表扬一次 ")
    case "3":
        print("奖励苹果4袋")
    case _:
        print("继续加油！")

print("程序结束")
```

```python
"""
    根据用户输入的月份 打印当前月份对应的天数
"""

month = int(input("请输入一个月份\n"))

match month:
    case 1 | 3 | 5 |  7 | 8 | 10 | 12:
        print("31天")
    case 4 | 6 | 9 | 11:
        print("30天")
    case 2:
        print("28天")
    case _:
        print("月份输入有误")

print("程序结束")

```

```python
"""
    在case'后边书写多个值 之间使用逗号分割
"""

n = (1,2,3)

match n :
    case 1 , 2 , 3:
        print("条件成立")

x = (1,2)
y = (1,3)
match x :  # y 能匹配
    case 1 , 2 | 3 :
        print("成立")


print("程序结束")


```

#### 6.6 三目运算符

````python
"""
    三目运算符 通常可以简化一些简单的if-else结构
"""

age = int(input("请输入一个年龄"))

if age >= 18:
    print("成年")
else:
    print("未成年")

print("成年" if age >= 18 else "未成年") # age >= 18 ? "成年" : "未成年"

print("------------------------------------------------")

a = 10
b = 20 if a > 5 else 30
print(b)

print("------------------------------------------------")

# 三目运算符还经常用于在return关键字之后 用于不同的情况下返回不同的值
````

### 7. 循环结构

#### 7.1 while循环

```python
"""
    while循环
    计算1~10之和

    任何循环都有四个必不可少的部分
        计数器初始化
        循环条件
        循环体
        计数器变化

    当前我们使用while循环处理的是 循环次数固定的情况
"""

get_sum = 0

i = 1 # 计数器初始化
while i <= 10:
    get_sum += i
    i += 1 # 在Java中可以书写为i++ Python中没有这种写法

print(f"1~10之和为：{get_sum}")

print("程序结束")
```

```python
"""
    使用while循环实现 循环次数不固定的情况

    需求：老师每天检查赵四的学习任务 如果成绩合格 则停止学习 否则 继续学习

    总结：while循环可以处理循环次数确定以及循环次数不确定的情况 通常用于处理循环次数不确定的情况
    因为循环次数确定 for循环书写更简洁  

"""
# 计数器初始化
answer = input("请输入你的学习成绩是否合格？y/n")

while answer == "n": #循环条件
    print("继续学习：下午敲打码，上午背概念") # 循环体
    answer = input("请输入你的学习成绩是否合格？y/n") #计数器变化


print("程序结束")

```

#### 7.2 for循环和range函数

> 1）**range()**
>
> 作用：函数可以生成数列，它返回一个可迭代对象。
>
> **语法：****range(****[****start,****]** **stop[, step])**
>
> Ø start: 生成序列的起始值--包含  默认0
>
> Ø stop:生成序列的结束值--不包含
>
> Ø step:生成序列的步长 默认为1
>
> 如果为正数：生成的序列是递增的，要求起始值 < 结束值
>
> 如果为负数：生成的序列是递减的，要求起始值 > 结束值
>
> 如果stop小于或等于 start且step为正数，或者stop大于或等于start且step为负数，range() 函数将生成一个空序列。
>
> 指定生成到stop（不包含stop）的数列，默认从0开始。

```python
"""
    使用for循环计算1~10之和
"""

result = 0

for i in range(1,11):
    result += i

print(f"1~10之和为{result}")
print("程序结束")
```



```python
"""
    遍历字符串  列表
    遍历：注意对序列中的元素进行访问 称之为遍历
"""

for i in  "abc":
    print(i)

print("-" * 100)

for i in [11,2,33,49,53,62]:
    print(i)




print("程序结束")
```

```python
"""
    range()函数的各种用法
"""

for i in range(10):
    print(i)

print("-" * 100)

for i in range(1,10):
    print(i)

print("-" * 100)

for i in range(5,-5,-1):
    print(i)

print("-" * 100)

for i in range(5,-5,-2):
    print(i)

print("-" * 100)

for i in range(1,11,3):
    print(i)

print("-" * 100)

for i in range(5,0,-1):
    print(i)
```

#### 7.3 多重循环

```python
"""
    嵌套循环的运作流程 以及  打印图案的规律
    外层循环与内层循环：外层循环执行一次 内层循环要执行一轮

    可以使用循环 打印图案 正三角形 平行四边形等等
"""

for j in range(6):  # 行
    for i in range(3): # 列
        print("*",end="")
    print()

print("-" * 50)


for i in range(1,10):
    for j in range(1,i + 1):
        print(f"{i} * {j} = {i * j}" , end= "\t")
    print()


```

