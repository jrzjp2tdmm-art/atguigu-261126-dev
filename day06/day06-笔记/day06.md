## day06

### 1. lambda表达式

#### 1.1 介绍

```python
"""
    lambda表达式 匿名函数 面向函数编程思想
    面向函数编程思想的编程语言代表 Haskell   Python引入了面向函数编程的思想
    使得Python的代码编写可以更加灵活 Python是支持 面向对象 面向过程 面向函数


    匿名函数：没有名字的函数 使用lambda关键字开头 后续紧接着书写 形参列表 和 函数体   只能写一条语句

    匿名函数存在的意义：用于简化代码的书写 通过调用其他函数 或者 只书写一条语句写法 提高开发效率
"""


def f1(a, b):
    print("f1函数执行……", a, b)


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mult(a, b):
    return a * b


def div(a, b):
    return a / b


def calc(a, b, oper_func):
    return oper_func(a, b)


print(calc(10, 20, add))
print(calc(10, 20, sub))
print(calc(10, 20, mult))
print(calc(10, 20, div))

print("*" * 100)

print(calc(10, 20, lambda c, d: c + d))

print(type(add))
print(type(lambda a , b : a + b))


```

#### 1.2 常用函数

```python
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


result = reduce(lambda total_age,person : total_age + person["age"],person_list, 0)

print(result)





```



### 2. 函数的注释

```python
"""
    函数的注释
"""

def f1(name : str , age : (1,100) , sex : "用户的性别") -> bool:
    """
    用于演示函数注释的函数
    :param name:  用户的姓名
    :param age:  用户的年龄
    :param sex:  用户的性别
    :return: 返回用户是否成年
    """
    print(name)
    print(age)
    print(sex)
    return "abc"


result = f1(12,200,"你好")

print(result)
```



### 3. 作用范围

#### 3.1 LEGB

````python
"""
    作用范围
    表示 变量 等一些数据的作用 可以在哪些范围使用
    Python中的范围 四种
    L Local 局部作用域
    E Enclosing 嵌套作用域
    G Global 全局作用域
    B Builtins 内建作用域(Python解释器自带 提供好的  )

    当我们访问一个变量 会默认从以上四个范围进行查找 直到找到为止 如果找不到 则报错

"""

# len = "Global 全局作用域的len变量"

def outer():
    # len = "Enclosing 嵌套作用域的len变量"
    def inner():
        # len = "Local 局部作用域的len变量"
        print(len)
    inner() # 在outer()函数内调用inner()函数


outer()
````

#### 3.2 global关键字

```python
"""
    global关键字

    global ： 表示显式说明 使用全局作用域的变量
"""

num = 100
def f1():
    global num
    num = 200
    print("函数内打印num取值：",num)

f1()
print("函数外打印num取值：",num)
```



#### 3.3 nonlocal关键字

```python
"""
    nonlocal关键字
    nonlocal表示不使用默认局部作用域的变量 而是使用嵌套作用域的变量
    注意：使用nonlocal关键字必须有嵌套函数 否则不允许使用
"""


def outer():
    num = 100
    def inner():
        nonlocal num
        num = 200
        print("内层函数打印局部作用域是num取值：",num)
    inner()
    print("外层函数打印局部作用范围的num取值：",num)

outer()

```





### 4. 文件读写

#### 4.1 读取文本文件

```python
"""
    读写文件底层使用IO流 流使用完毕 必须要关闭 否则容易造成资源泄露
    读文件 绝对路径的方式

    默认读取文件的编码格式是按照本地平台(操作系统)来设定 我们使用中文操作系统默认的读取的编码格式为GBK

    ANSI 不是固定分编码格式 是跟随操作系统灵活变化的 在中文操作系统中表示 GBK
"""



# open("C:\\Users\\WHD\Desktop\\a.txt")
# file = open("C:/Users/WHD/Desktop/a.txt",encoding="utf-8")
file = open("C:/Users/WHD/Desktop/a.txt") #默认使用GBK

read_data = file.read()

print(read_data)

file.close() #关闭文件 关闭流
```

````python
"""
    相对路径读取文件
"""
# 在上一级目录中的 b.txt 
file = open("../b.txt",encoding="utf-8")

print(file.read())

file.close()

print("*" * 100)

# 在同级目录中的 c.txt 
file = open("./c.txt",encoding="utf-8")

print(file.read())

file.close()


````

#### 4.2 写入文本文件

````python
"""
    write() 写入文件
    相对路径写入
"""

file = open("./d.txt","a") # w 覆盖写入 a 追加写入

file.write("hello world 世界你好 6666 1\n")
file.write("hello world 世界你好 6666 2\n")
file.write("hello world 世界你好 6666 3\n")

file.close()

````

```python
"""
    绝对路径写入
"""

file = open("C://Users//WHD//Desktop//b.txt","w")

file.write("世界你好  hello world  666")

file.close()
```



#### 4.3 读写二进制文件

```python
"""
    读写二进制文件
"""
reader = open("C:\\Users\\WHD\\Desktop\\抓鱼.jpg","rb")

read_data = reader.read()

print(read_data)

writer = open("./copy.jpg","wb")

writer.write(read_data)

reader.close()
writer.close()



```

#### 4.4 读写大文件优化操作

> read(size) 如果读写的是文本文件 size为字符数  如果是二进制文件 单位为字节 

```python
"""
    读取大文件的优化
    对于一些较大的文件 不应该一次性全部读取 有可能超出内存大小
    我们应该多次少量的读取 直到读取完毕
"""

def copy_file(src_file,dest_file):
    reader = open(src_file,"rb")
    writer = open(dest_file,"wb")

    # read(1024) 表示每次读取1024个字节  byte
    while content := reader.read(1024):
        writer.write(content)


copy_file("C:\\Users\\WHD\\Desktop\\抓鱼.jpg","./fish.jpg")
```



#### 4.5 读取整行数据

```python
"""
    读取文本文件 可以按照行读取
"""


file = open("../b.txt",encoding="utf-8")

# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")


print(file.readlines())  #读取所有行 存放到列表中
# ['hello world 世界你好 6666 1\n', 'hello world 世界你好 6666 2\n',
# 'hello world 世界你好 6666 3\n', 'hello world 世界你好 6666 4\n',
# 'hello world 世界你好 6666 5\n',
# 'hello world 世界你好 6666 6\n', 'hello world 世界你好 6666 7']


```



#### 4.6 walk()函数

```python
"""
    walk()函数 用于遍历文件 可以获取当前所在位置 文件夹名称 以及子文件的名称
"""
import os


for root,dir_name,file_name in os.walk("C://Users//WHD//Desktop"):
    print("当前位置",root)
    print("文件夹名称",dir_name)
    print("文件名称",file_name)


```



### 5. 面向对象

#### 5.1 万物皆对象

> 世界是由什么组成的？
>
> 世界是由对象组成。不同的对象所属于不同的分类。比如：各种房屋建筑、电脑、水杯、你身边的同桌，好朋友等等。
>
> 分类是人们认识世界一个很自然的过程。
>
> 世界中的任何事物，我们都可以将其理解为对象。通过分析其特征和行为，通过属性和方法将其描述完整。

#### 5.2 特征-属性

> 一类事物共同拥有的信息，称之为特征。在代码中通过属性描述。

#### 5.3 行为-方法

> 一类事物共同拥有的动作，称之为行为。在代码中通过方法描述。

#### 5.4 类和对象的关系

> 类是对象的抽象，对象是类的具体。
>
> 类表示某一个类事物，比如人类，电脑类等等
>
> 对象表示现实存在的事物，比如你的同桌，你的发小，好基友，蔡徐坤……你的电脑……等等
>
>
>
> 类表示某一个类事物。
>
> 对象是某一个具体的事物。

#### 5.5 创建类和对象

```python
"""
    编写类 创建对象
    学生：
        属性-特征：姓名 年龄 身高 性别  学号 ……
        方法-行为：吃饭 睡觉 学习 运动

    类名：大写驼峰 每个单词首字母大写 其余字母小写

    self 表示当前对象 即当前代码中正在使用的对象  类似于Java中this

    我们书写在__init__函数中的 代码 属于动态的临时给当前对象添加属性

    f : field 字段 即属性 即实例变量  实例属性   instance variable
    m : method 方法

    实例：instance 对象

    isinstance 判断某个对象是否属于某个类的实例 类型的对象

"""

class Student:

    def __init__(self,name,age,height,sex ,stu_no):
        self.name=name
        self.age=age
        self.height=height
        self.sex = sex
        self.stu_no=stu_no


    def eat(self):
        print(f"{self.name}在吃饭")

    def study(self):
        print(f"{self.name}在学习")

    pass

s1 = Student("赵四" , 20 , 188,"男" ,"1001")

# 通过对象访问属性
# 格式 对象名.属性名

print(s1.name)
print(s1.age)
print(s1.height)
print(s1.sex)
print(s1.stu_no)

# 对象访问方法
# 格式  对象名.方法名
s1.eat()
s1.study()


s2 = Student("刘能" , 20 , 177,"男" ,"1002")

print(s2.name)
print(s2.age)
print(s2.height)
print(s2.sex)
print(s2.stu_no)
s2.eat()
s2.study()

```

#### 5.6 类属性和实例属性

|          | 类属性   | 实例属性             |
| -------- | -------- | -------------------- |
| 书写位置 | 类中     | init函数中           |
| 内存     | 只有一份 | 每个对象单独维护一份 |

````python
"""
    类变量  类属性
    直接书写在类中  在内存中只有一份  可以被当前类的所有对象共享
"""

class Person:
    # 类变量 类属性
    home = "earth"

    def __init__(self,name,age):
        self.name=name
        self.age=age


Person.home = "地球"


p1 = Person("赵四", 20)
print(p1.name)
print(p1.age)
print(p1.home)



p2 = Person("大拿", 22)
print(p2.name)
print(p2.age)
print(p2.home)

print(Person.home)
````

#### 5.7 实例方法、类方法、静态方法

|      | 实例方法               | 类方法                                             | 静态方法                                        |
| ---- | ---------------------- | -------------------------------------------------- | ----------------------------------------------- |
| 特征 | 第一个参数必须为self   | 第一个参数必须为cls 并且通过@classmethod装饰器修饰 | 没有必须的参数，必须通过@staticmethod装饰器修饰 |
| 调用 | 必须通过实例(对象)调用 | 可以通过类名加点调用，也可以通过对象名加点调用     | 可以通过类名加点调用，也可以通过对象名加点调用  |

```python
"""
    类变量  类属性
    直接书写在类中  在内存中只有一份  可以被当前类的所有对象共享
"""


class Person:
    # 类变量 类属性
    home = "earth"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def print(cls):
        print(cls.home)
        print("Person类中的类方法")

    @staticmethod
    def info():
        print("Person类中的静态方法")


Person.print()

p1 = Person("赵四", 20)
p1.print()

Person.info() # 推荐调用方式
p1.info() # 不推荐这样调用



```

### 6. 特殊函数

#### 6.1 del函数

```python
"""
    __del__()函数 特殊的魔法函数 在当前对象被垃圾回收将自动调用
"""


class Person:
    def __del__(self):
        print(f"当前对象被垃圾回收了，当前对象的id为{id(self)}")

p1 = Person()

p2 = p1

del p1

print("程序结束")
```



#### 6.2 str函数

````python
"""
    __str__() 魔法函数  当我们输出一个对象 将自动调用此对象的__str__()魔法函数


    所有的类都默认继承自object类 而这类中定义了 __str__()魔法函数 如果某个子类中
    没有显式书写__str__() 则调用顶级父类中的
"""



class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    def __str__(self):
        return f"Person(name={self.name},age={self.age}) "

    pass


p1 = Person("赵四" ,20)
print(p1)
# print(p1.__str__())
````



