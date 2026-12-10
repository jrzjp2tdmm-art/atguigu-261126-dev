## day05

### 1. Set集合

#### 1.1 创建和常用操作

```python
"""
    set底层复用字典 我们存放在set中的元素 Python自动给我们存放在字典中键的位置
    set集合 创建和使用
    无序 并且 顺序会随着元素的变化而变化
"""

print("-----------------------------创建集合------------------------------------")

s1 = {1,2,3,4}
print(s1)

s2 = set([1,2,3,4])
print(s2)

s3 = set()
print(s3)

d1 = {}
print(d1,type(d1))

s4 = {x for x in range(5)}
print(s4)

print("-----------------------------创建添加元素------------------------------------")

s1 = {2,3,4,None, "a" ,2.5 , False}

# print(s1.add(1))  #此函数没有返回值 在Python中没有返回值的函数 将默认返回None
print(s1.add(5))  # 不管添加成功或者是失败 都返回None

print(s1)

s1.add(True)  # 如果集合中存在1 则不能添加True 如果存在True 则不能添加1
print(s1)

print("-----------------------------创建删除元素------------------------------------")

s1 = {2,3,4,None, "a" ,2.5 , False}

s1.remove(2)

print(s1)

# s1.remove(5)  #KeyError 因为底层复用字典删除的操作

# print(s1)

print("-----------------------------集合 求和 最大值 最小值  ------------------------------------")

s1 = {2,3,4,2.5 , False}

print(max(s1))
print(min(s1))
print(sum(s1))

```

#### 1.2 遍历

```python
"""
    集合的遍历  因为集合没有下标 也没有键 所以无法像列表 元组 字典一样
    获取根据下标或者键 获取单个元素  集合中要获取元素只能获取全部 不能获取某一个
"""

s1 = {1,2,3,4,5}

for i in s1:
    print(i)



```

### 2. 容器对比

![](img/容器对比.png)

### 3. 函数

#### 3.1 概念

> 一些列代码指令的集合，用于实现特定的功能，可以反复调用。

#### 3.2 问题

```python
"""
    函数的概念引入
    以下代码存在的问题 ：存在冗余 多余的 重复的代码 我们不应该重复编写 而是编写一次 多次调用
"""

print("床前明月光")
print("----------")

print("疑是地上霜")
print("----------")

print("举头望明月")
for i in range(10):
    print("-", end="")
print()

print("低头思故乡")
for i in range(10):
    print("-", end="")
print()

```

#### 3.3 使用函数进行优化

```python
"""
    通过函数优化 fun_1 模块中的代码
    函数的定义：
    def 函数名():
        函数体

    函数的调用：在需要调用函数的位置 直接书写函数名即可

    优点：提高代码的可读性 可维护性(可扩展性) 重用性
"""

def print_sign():
    for i in range(10):
        print("*" , end="")
    print()



print("床前明月光")
print_sign()

print("疑是地上霜")
print_sign()

print("举头望明月")
print_sign()

print("低头思故乡")
print_sign()
```

#### 3.4 单个参数

````python
"""
    函数的参数  函数声明与调用者之间传递的数据 称之为参数
        形参：形式参数 函数定义的时候声明的参数
        实参：函数调用的时候 实际传入的参数

    需求：通过参数优化诗句的打印 使用户可以灵活的控制符号的数量

    实参必须满足形参的数量要求

"""

def print_sign(count:int):  # count 属于形参
    for i in range(count):
        print("*" , end="")
    print()

print("床前明月光")
print_sign(10) #10 属于实参

print("疑是地上霜")
print_sign(8) # 8 属于实参

print("举头望明月")
print_sign(9) # 9 属于实参

print("低头思故乡")
print_sign(7) # 7 属性实参
````

#### 3.5 多个参数

```python
"""
    使用多个参数实现灵活的控制符号的数量 和 符号的类型
"""


class Student:
    def eat(self):
        pass
    pass

def print_stu(stu:Student):
    stu.eat()



def print_sign(count:int,sign:str):
    for i in range(count):
        print(sign,end="")
    print()



print("床前明月光")
print_sign(8,"^")

print("疑是地上霜")
print_sign(8,"#")

print("举头望明月")
print_sign(7,"$")

print("低头思故乡")
print_sign(6,"%")
```

### 4. 参数传递

#### 4.1 位置参数和关键字参数

> 位置传参和关键字传参
> 位置传参：即按照形参执行的位置顺序传入
> 关键字传参：形参名=值,形参名=值
>
> 位置传参和关键字传参混合使用：关键字传参必须书写在位置传参之后 否则报错

````python
"""
    位置传参和关键字传参
    位置传参：即按照形参执行的位置顺序传入
    关键字传参：形参名=值,形参名=值

    位置传参和关键字传参混合使用：关键字传参必须书写在位置传参之后 否则报错
"""


def print_sign(count: int, sign: str):
    for i in range(count):
        print(sign, end="")
    print()


print("床前明月光")
print_sign(10, "%")

print("疑是地上霜")
print_sign(count=10, sign="$")

print("举头望明月")
print_sign(sign="&", count=11)

print("低头思故乡")
print_sign(10, sign="A")


def fun_1(a, b, c, d):
    print(a, b, c, d)


fun_1(1, 2, 3, 4)
fun_1(a=1, b=2, c=3, d=4)
fun_1(d=1, a=3, c=2, b=5)
fun_1(1,2,3 , d= 4)
fun_1(1,2,c = 3 , d= 4)
fun_1(1,b = 2,c = 3 , d= 4)

````

#### 4.2 解包传参

```python
"""
    解包传参
"""

def fun_1(a,b,c):
    print(a,b,c)

fun_1(1,2,3)
fun_1(a = 1, b = 2, c = 3)

l1 = [1,2,3]
fun_1(l1[0],l1[1],l1[2])

fun_1(*l1)

t1 = (1,2,3)
fun_1(*t1)

set1 = {1,2,3}
fun_1(*set1)  #不推荐使用集合解包传参 因为位置不固定

set1 = {"hello" , "world" , "abc"}
fun_1(*set1) #不推荐使用集合解包传参 因为位置不固定

d1 = { "b" :True , "c" : 2.5,"a" : 100 ,}
fun_1(*d1)
fun_1(**d1)


fun_1(*"123")



```

#### 4.3 可变长参数

```python
"""
    可变长参数 表示可以接收0个或者多个实参

    kw keyword args  arguments
"""

def fun1(*args):
    print("fun1函数开始执行")
    print(args)
    print("fun1函数执行完毕")

fun1()
fun1(1)
fun1(1,2,3,4)

def fun2(**kwargs):
    print(kwargs)

fun2()
fun2(a = 1)
fun2(a = 1,b = 2)
fun2(a = 1,b = 2,c = 3)
fun2(a = 1,b = 2,c = 3,d = 4)

# 可变长参数 必须定义在形参列表的末尾
def fun3(a,b,*args):
    print(a)
    print(args)
    print(b)


fun3(1,2,3,4,5,6)

# 位置参数的可变长参数 和 关键字参数的可变长参数 可以同时存在 但是每一种只能存在一个
# def fun4(*args1,*args2):
#     print(args1)
#     print(args2)

def fun5(*args,**kwargs):
    print(args)
    print(kwargs)



fun5()
fun5(1,2,3,4,a = 1,b = 2,c = 3,d = 4)
```

#### 4.4 默认值参数

```python
"""
    默认值参数
"""


def fun1(a, b, c = True):
    print(a,b,c)

fun1(1,2)
fun1(1,2,False)
fun1(1,2,3)


def fun2(a, c,b = True,):
    print(a,b,c)

fun2(1,2)


def fun3(a,*args,c = True):
    print(a)
    print(args)
    print(c)


fun3(1,2,3,4)

```

#### 4.5 强制约束参数的传递规则

```python
"""
    强制约束必须使用关键字传参或者位置传参
    / 之前 必须为位置参数
    * 之后 必须为关键字参数
    / 与 * 之间的没有要求 可以任意传递
"""


def fun1(a, b, /, c, d, *, e, f):
    print(a, b, c, d, e, f)

fun1(1,2,3,4,e = 5,f = 6)
fun1(1,2,3,d = 4,e = 5,f = 6)
fun1(1,2,c = 3,d = 4,e = 5,f = 6)
# fun1(1,2,c = 3,4,e = 5,f = 6) #报错 位置参数必须在关键在参数之前

```

#### 4.6 直接赋值

![](img/直接赋值.png)

```python
"""
    关于参数传递的内存细节

     深拷贝 浅拷贝 直接赋值 区别？
"""

def fun1(num):
    print("fun1函数中第一次打印id",id(num))
    num += 1
    print("fun1函数中第二次打印id",id(num))
    print(f"fun1函数中a的取值为：{num}") # 11

a = 10
print("a变量的id",id(a))
fun1(a)
print(a) # 10


print("*" * 100)

def fun2(nums : list):
    print("函数中第一次打印，nums:" , id(nums))
    nums.append(10)
    print("fun2函数中打印nums的取值：",nums)
    print("函数中第一次打印，nums:", id(nums))

l1 = [1,2,3]
print("l1:" ,id(l1))
fun2(l1)
print(l1)


```



#### 4.7 浅拷贝

![](img/浅拷贝.png)

**浅拷贝 外层是新创建的对象 内层继续复用原来的对象**

```python
"""
    浅拷贝 外层是新创建的对象 内层继续复用原来的对象
    深拷贝 内外都是新创建的对象
"""

import copy as c

l1 = [1, 2, 3, [33, 44, 55]]

l2 = l1[:]

print(id(l1) , id(l2))
print(id(l1[0]), id(l2[0]))
print(id(l1[1]), id(l2[1]))
print(id(l1[2]), id(l2[2]))
print(id(l1[3]), id(l2[3]))

l2[3].append(666)

print(l1)
print(l2)


print("*" * 100)


l3 = [1, 2, 3, [33, 44, 55]]

l4 = l3.copy()

print(id(l3), id(l4))
print(id(l3[0]), id(l4[0]))
print(id(l3[1]), id(l4[1]))
print(id(l3[2]), id(l4[2]))
print(id(l3[3]), id(l4[3]))

print("*" * 100)

l5 = [1, [2, 3], [33, 44]]

l6 = c.copy(l5)

print(id(l5), id(l6))
print(id(l5[0]), id(l6[0]))
print(id(l5[1]), id(l6[1]))
print(id(l5[2]), id(l6[2]))

print(l5 is l6)
print(l5[0] is l6[0])
print(l5[1] is l6[1])
print(l5[2] is l6[2])
```



#### 4.8 深拷贝

![](img/深拷贝.png)

```python
"""
    深拷贝 唯一写法 copy.deepcopy()
     深拷贝 内外都是新创建的对象
"""

import copy

l1 = [[1], [2, 3], [33, 44, 55]]

l2 = copy.deepcopy(l1)

print(id(l1), id(l2))
print(id(l1[0]), id(l2[0]))
print(id(l1[1]), id(l2[1]))
print(id(l1[2]), id(l2[2]))


print("-" * 100)

l3 = [1,2,3,4]
l4 = copy.deepcopy(l3)

print(id(l3), id(l4))
print(id(l3[0]), id(l4[0]))
print(id(l3[1]), id(l4[1]))
print(id(l3[2]), id(l4[2]))
print(id(l3[3]), id(l4[3]))

print("-" * 100)

l5 = ["a" , "b" , "c" , "d"]
l6 = copy.deepcopy(l5)
print(id(l5), id(l6))
print(id(l5[0]), id(l6[0]))
print(id(l5[1]), id(l6[1]))
print(id(l5[2]), id(l6[2]))
print(id(l5[3]), id(l6[3]))
```



### 5. 返回值

> 需求：编写函数计算两个整数之和  在函数之外判断最终的和属于奇数还是偶数
>
> return表示结束函数 并且返回数据
> 返回给谁？返回给调用者
> Python中每个函数都有返回值 如果没有显式声明 默认返回None

```python
"""
    需求：编写函数计算两个整数之和  在函数之外判断最终的和属于奇数还是偶数

    return表示结束函数 并且返回数据
    返回给谁？返回给调用者
    Python中每个函数都有返回值 如果没有显式声明 默认返回None
"""

def add(a : int,b : int):
    print(f"a与b之和为：{a + b}")


add(2,2)

if 4 % 2 == 0:
    print("偶数")
else:
    print("奇数")

print("-" *   100)

def addition(a : int,b: int):
    print(f"a与b之和为：{a + b}")
    result = a + b
    return result
    print()  # This code is unreachable 

my_sum = addition(22,2)

print("偶数" if my_sum % 2 == 0 else "奇数")


```



### 6. return的各种写法

```python
"""
    return关键字各种写法
"""

def fun1(a:int):
    # if a % 2 == 0:
    #     return "偶数"
    # else:
    #     return "奇数"
    return "偶数" if a % 2 == 0 else "奇数"

def is_even(a : int):
    # if a % 2 == 0:
    #     return True
    # else:
    #     return False
    return a % 2 == 0

def is_even2(a:int):
    # if a % 2 == 0:
    #     return 0
    # else:
    #     return 1
    return a % 2


def fun2(a:int):
    if a % 2 == 0:
        return "偶数"
    return "奇数"

result = fun2(4)
print(result)
```

### 7. break和return的区别

```python
"""
    return和break的区别

    只写return后边不加数据 此时return只表示结束函数
"""

def fun1():
    for i in range(10):
        if i == 5:
            break  # return 注意两者的区别
        print(i)

    print("函数结束")

fun1()
```

### 8. return后返回多个数据

```python
"""
    return后返回多个数据
"""

def f1():
    return 100 , 2, True,[1,2,3],(1,2,3),"abc"

result = f1()
print(result) # (100, 2, True, [1, 2, 3], (1, 2, 3), 'abc')
```

### 9. 函数多级调用

```python
"""
    自定义的函数之间可以互相调用 书写函数名即可
    函数执行的顺序
    函数需要进栈(stack) 先进后出 FILO First In Last Out    堆(heap)
"""


def f2():
    print("f2函数开始执行2")
    print("f2函数执行完毕3")


def f1():
    print("f1函数开始执行1")
    f2()
    print("f1函数执行完毕4")


f1()
```

### 10. 递归

```python
"""
    递归 recursion recursive

    递归主要特征：
        1.函数自己调自己
        2.必须有正确的出口(结束条件)


    递归：递进和回归 是将一个大的问题 拆分为若干个小的问题 随着小问题的逐个解决 大问题迎刃而解

    举例：
        赵四 刘能 大拿 小宝 富贵

    使用递归解决：1~5之和
    阶乘
    遍历文件 各种算法中 大量的使用递归  递归的效率通常比较高 比如在算法中 有递归的算法 时间复杂度 较低
"""


def f1():
    f1()


# f1() # RecursionError: maximum recursion depth exceeded


def get_sum_5():
    """
        此函数用于计算1~5之和
    :return:
    """
    return 5 + get_sum_4()


def get_sum_4():
    """
        此函数用于计算1~4之和
    :return:
    """
    return 4 + get_sum_3()  # 4 + 6


def get_sum_3():
    """
        此函数用于计算1~3之和
    :return:
    """
    return 3 + get_sum_2()  # 3 + 3


def get_sum_2():
    """
        此函数用于计算1~2之和
    :return:
    """
    return 2 + get_sum_1()  # 2 + 1


def get_sum_1():
    """
        此函数用于返回1
    :return:
    """
    return 1


print(get_sum_5())  # 属于打印函数的返回值


def get_sum(num: int):
    if num == 1:
        return 1
    return num + get_sum(num - 1)


print(get_sum(100))


def factorial(num: int):
    if num < 0:
        raise Exception("不能传入负数")  # 抛出异常 即后续代码不再执行
    if num == 1 or num == 0:
        return 1
    return num * factorial(num - 1)


print(factorial(0))

```

