## day10

### 1. 生成器send()函数

```python
"""
    生成器send()函数

    send()用于唤醒生成器(继续执行，执行下一次应该停止的位置  yield) 并且向生成器发送数据


    next()和send()的区别？
        next()只用于唤醒生成器
        send()也可以唤醒生成器 可以发送数据给生成器

    使用send()注意事项：
        1.在没有启动生成器之前不能直接send()非None数据  会报错
        TypeError: can't send non-None value to a just-started generator

        2.可以直接send(None) 表示启动生成器 等价于 next(生成器对象)
"""

def f1():
    print("函数中的第1条语句")
    yield 1
    print("函数中的第2条语句")
    yield 2
    print("函数中的第3条语句")
    yield 3

gen_1  = f1()
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))


print("-" * 100)

def f2():
    print("函数中的第1条语句")
    get_value1 = yield 1
    print("通过send函数第一次发送的数据，get_value1的取值为" , get_value1)
    get_value2 = yield 2
    print("通过send函数第二次发送的数据，get_value2的取值为", get_value2)
    yield 3

gen_2 = f2()

# print(next(gen_2))
# print(gen_2.send(100))
# print(gen_2.send(200))

print(gen_2.send(None))
print(gen_2.send(100))
print(gen_2.send(200))
```

```python
"""
    使用send函数优化斐波那契数列的打印
    可以指定从任意的位置开始打印 比如 用户传入10  那么后续为11 21 32 53 ……
"""


def fibo():
    a , b = 0, 1
    while True:
        result = yield a
        if result:
            a , b = result, result + 1
        else:
            a, b = b, a+b

gen_1 = fibo()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))

print(gen_1.send(10))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
```

### 2. 闭包

```python
"""
    closure 闭包
    闭包三要素：
        1.外层函数嵌套内层函数
        2.内层函数中引用外层函数中的变量
        3.在外层函数中将内层函数对象作为返回值返回

    闭包属于外层函数返回了一个有状态的内层函数
"""

def outer(a):
    def inner(c):
        print(a + c)
    return inner


get_inner1 = outer(1) # 这里将获取到一个有状态的内层函数 状态为外层函数的参数取值为a
print(type(get_inner1) , get_inner1)

get_inner1(2)
get_inner1(3)
get_inner1(4)
get_inner1(5)


print("-" * 100)

get_inner2 = outer(2)

get_inner2(3)
get_inner2(4)
get_inner2(5)
get_inner2(6)
get_inner2(7)
```



```python
"""
    根据倍率进行乘法计算
    通过闭包可以实现 倍率固定 同时又可以随时灵活的变化
    封装(隐藏)底层实现细节 简化调用过程 提高程序的扩展性
"""

def outer(rate):
    def inner(num):
        return num * rate
    return inner

get_inner = outer(2)

print(get_inner(3))
print(get_inner(4))
print(get_inner(5))
print(get_inner(6))

print("-" * 100)

get_inner1 = outer(3)
print(get_inner1(4))
print(get_inner1(5))
print(get_inner1(6))

```

### 3. 查看闭包中的值

```python
"""
    通过闭包实现 根据用户传入的员工编号计算年终奖
    按照薪酬保密制度 每个人只需要传入员工编号  和 年限   即可 计算年终奖

    计算规则：按照入职年限计算 入职一年 年终奖一个月薪资  入职两年   年终奖两个月薪资
"""

emp_dict = {"1001" : 10000 , "1002" : 20000 , "1003" : 30000 }

def outer_bonus(join_years):
    base = 5000
    def inner_bonus(emp_id):
        return join_years * emp_dict[emp_id] + base
    return inner_bonus


get_inner_bonus = outer_bonus(3)

print(get_inner_bonus("1001"))
print(get_inner_bonus("1002"))
print(get_inner_bonus("1003"))

print("-" * 100)

# 内层函数引用外层函数的变量地址值 引用
print(get_inner_bonus.__closure__) #对象元组 元组类型里边存的是对象 对象是cell类型

# co - code
# freevars  free  variables : 内层函数引用外层函数的自由变量
print(get_inner_bonus.__code__.co_freevars) # 获取到 内层函数引用外层函数的变量名称 字符串元素

print(get_inner_bonus.__closure__[0]) #获取带一个被引用变量的地址值 对象引用
print(get_inner_bonus.__closure__[0].cell_contents) # 将其对应的值获取到

print(get_inner_bonus.__closure__[1]) #获取带一个被引用变量的地址值 对象引用
print(get_inner_bonus.__closure__[1].cell_contents) # 将其对应的值获取到


```

### 4. 装饰器

#### 4.1 问题引入

> 这种写法存在大量的冗余 不合适

```python
"""
    decorator 装饰器
    回顾Python支持哪些编程思想
        OOP 面向对象
        POP 面向过程
        FP  面向函数
        AOP 面向切面  代理模式 代理思想
"""


def open_conn():
    print("开启数据库连接")


def close_conn():
    print("关闭数据库连接")


def add():
    open_conn()
    print("执行数据库添加操作")
    close_conn()


def remove():
    open_conn()
    print("执行数据库删除操作")
    close_conn()


def modify():
    open_conn()
    print("执行数据库修改操作")
    close_conn()


def query():
    open_conn()
    print("执行数据库查询操作")
    close_conn()


add()
remove()
modify()
query()
```

#### 4.2 使用闭包优化

```python
"""
    通过闭包的方式优化 dec_1 中的代码
"""


def conn_dec(func):
    def wrapper():
        print("开启数据库连接")
        func()
        print("关闭数据库连接")
    return wrapper


def add():
    print("执行数据库添加操作")


def remove():
    print("执行数据库删除操作")


def modify():
    print("执行数据库修改操作")

def query():
    print("执行数据库查询操作")

add_func = conn_dec(add)
add_func()
remove_func = conn_dec(remove)
remove_func()
modify_func = conn_dec(modify)
modify_func()
query_func = conn_dec(query)
query_func()


```

#### 4.3 使用装饰器优化

````python
"""
    使用装饰器优化dec_2 中的代码
"""

def conn_dec(func):
    def wrapper():
        print("开启数据库连接")
        func()
        print("关闭数据库连接")
    return wrapper

@conn_dec # wrapper = conn_dec(add)
def add():
    print("执行数据库添加操作")

@conn_dec   # wrapper = conn_dec(remove)
def remove():
    print("执行数据库删除操作")

@conn_dec
def modify():  # wrapper = conn_dec(modify)
    print("执行数据库修改操作")

@conn_dec # wrapper = conn_dec(query)
def query():
    print("执行数据库查询操作")


add()
remove()
modify()
query()
````



### 5. 装饰器返回值问题

```python
"""
    装饰器的返回值问题
    原来的函数是有返回值的 所以我们在装饰的内层函数中应该继续接收返回值
    继续返回 不管原来的被装饰的函数是否有返回值
"""


def outer_dec(func):
    def wrapper():
        print("开启数据库连接")
        result = func()
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add():
    print("执行添加操作")
    return "add函数的返回值"

@outer_dec
def remove():
    print("执行删除操作")

print(add())

print(remove())
```

### 6. 装饰器参数问题

```python
"""
    装饰器参数问题
"""

def outer_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add(a, b, c):
    print(a, b, c)
    print("添加数据成功")
    return "SUCCESS"


print(add(1, 3, 4))

print("_" * 100)

@outer_dec
def remove():
    print("执行删除操作")
    return "SUCCESS"


print(remove())


```

### 7. 多层装饰器

* 冗余的写法

```python
"""
    多层装饰器

    在实际工作中 我们的代码中通常要有日志记录这样的动作
    比如记录：时间(年月时时分秒) 函数调用了  参数是什么 返回值是什么 时间调用完毕了

"""

import datetime as dt


def outer_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper


@outer_dec
def add():
    print(f"{dt.datetime.now()}add函数执行了")
    print("添加数据成功")
    print(f"{dt.datetime.now()}add函数执行完毕")
    return "SUCCESS"


@outer_dec
def remove():
    print(f"{dt.datetime.now()}remove函数执行了")
    print("执行数据库删除操作")
    print(f"{dt.datetime.now()}remove函数执行挖鼻")

@outer_dec
def modify():
    print(f"{dt.datetime.now()}modify函数执行了")
    print("执行数据库修改操作")
    print(f"{dt.datetime.now()}modify函数执行完毕")

@outer_dec
def query():
    print(f"{dt.datetime.now()}query函数执行了")
    print("执行数据库查询操作")
    print(f"{dt.datetime.now()}query函数执行完毕")


add()
remove()
modify()
query()
```

* 多层装饰器优化

```python
"""
    使用多个装饰器优化dec_1中的代码
    多层装饰器
    装饰顺序：从下往上
    执行顺序：从上往下
"""

import datetime as dt

def conn_dec(func):
    def wrapper(*args, **kwargs):
        print("开启数据库连接")
        result = func(*args, **kwargs)
        print("关闭数据库连接")
        return result
    return wrapper

def log_dec(func):
    def wrapper(*args, **kwargs):
        print(f"时间：{dt.datetime.now()} ，{func.__name__}函数执行了")
        result = func(*args, **kwargs)
        print(f"时间：{dt.datetime.now()} ， {func.__name__}函数执行完毕")
        return result
    return wrapper

@log_dec
@conn_dec
def add():
    print("执行添加操作")
    return "SUCCESS"


add()



```

### 8. 带参数的装饰器

```python
"""
    带参数的装饰器
    必须有三层嵌套函数
        最外层 用于接收装饰器参数
        中间层 终于接收被装饰的函数
        最内层 装饰函数

    需求：实际工作中我们的日志是日志等级的  比如  INFO ERROR WARN
    在装饰器中我们可以支持用户传入日志等级 (模拟操作 实际工作不需要人为传入)
"""
import datetime as dt

def log_dec(level):
    def acc_func(func):
        def wrapper(*args, **kwargs):
            print(f"【日志等级{level}】:{dt.datetime.now()} {func.__name__}执行了")
            result = func(*args, **kwargs)
            print(f"【日志等级{level}】:{dt.datetime.now()} {func.__name__}执行完毕")
            return result
        return wrapper
    return acc_func


@log_dec(level="ERROR")
def add():
    print("执行添加操作")
    return "SUCCESS"


add()
```



### 9. 类装饰器

```python
"""
    类装饰器  编写类作为装饰器使用

    类中必须书写两个函数
    __init__ 用于接收被装饰的函数对象
    __call__ 用于装饰函数
"""

class Logger:
    def __init__(self,func):
        self.func = func

    def __call__(self,*args,**kwargs):
        print(f"{self.func.__name__}函数执行了")
        result = self.func(*args,**kwargs)
        print(f"{self.func.__name__}函数执行完毕")
        return result


@Logger
def add():
    print("执行添加操作")
    return "SUCCESS"


print(add())
```

