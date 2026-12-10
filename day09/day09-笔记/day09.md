## day09

> ctrl +  数字  对应数字标题的快捷键

### 1. 模块和导入

#### 1.1 全部导入

```python
"""
    模块1
"""

_a = 100
b = 200
c = 300

def _f1():
    print("以下划线开头的_f1函数")

def f2():
    print("f2函数")

def f3():
    print("f3函数")



```

```python
"""
    使用module_1模块的内容
"""

import module_1 # 全部导入

print(module_1._a)  # Access to a protected member _a of a module  不推荐访问 但是不报错
print(module_1.b)
print(module_1.c)

module_1._f1()  # Access to a protected member _a of a module  不推荐访问 但是不报错
module_1.f2()
module_1.f3()

```

```python
"""
    全部导入
    导入module_1  通过取别名的方式进行访问
"""

import module_1 as m1  # import 模块名 [as 别名]

print(m1._a)
print(m1.b)
print(m1.c)

m1._f1()
m1.f2()
m1.f3()
```

#### 1.2 局部导入

````python
"""
    局部导入
    导入某个指定模块的一部分内容
    语法：from 模块名 import 内容名1 [as 别名],内容名1 [as 别名]
"""

from module_1 import _a,b,_f1,f2


print(_a)
print(b)
# print(c) #报错 NameError: name 'c' is not defined

_f1()
f2()
# f3()  # NameError: name 'f3' is not defined



````

````python
"""
    局部导入 并且取别名
"""

from module_1 import  _a as a,b as b1 , _f1 as f1


print(a)
print(b1)
f1()
````

#### 1.3 同名不同模块的内容

```python
"""
    模块2
"""

a = "模块2中的a变量"
```

```python
"""
    模块3
"""

a = "模块3中的a变量"
```

```python
"""
    在同一个模块中访问 位于不同模块 相同名称的内容
"""

import module_2  # 全部导入
import module_3  # 全部导入

print(module_2.a)
print(module_3.a)


print("_" * 100)

from module_2 import a as a1
from module_3 import a as a2

print(a1)
print(a2)


```

#### 1.4 import *的情况

> 下划线开头的内容 值针对于import * 这种写法 约束 其他的依然可以访问 
>
> 但是不推荐访问下户线开头的内容  

```python
"""
    模块3  存在一些以下划线开头(私有的)的内容
"""

_a = 100
b = 200

def _f1():
    print("_f1函数")

def f2():
    print("f2函数")

```



```python
"""
    import * 这种方式表示导入全部内容 但是不包括_下划线开头的内容
"""

from module_4 import *

# print(_a) #  NameError: name '_a' is not defined
print(b)

# _f1() # NameError: name 'f1' is not defined
f2()
```

#### 1.5 模块的查找顺序

```python
"""time模块 用于测试与Python内置模块同名的time是否生效"""


def sleep(seconds : int):
    print("骗你的 没有休眠 哈哈哈哈")
```

```python
"""
    关于模块的搜索顺序问题

    1.先从内置的模块中查找(被编译到Python.exe文件中的模块)
    2.当前目录中查找(当前模块所在的目录)
    3.PYTHONPATH环境变量
    4.标准库(安装Python解释器自带的一些库 但是并未被编译到Python.exe文件中)
    5.第三方库 (其他的公司、组织、结构编写的库 我们通过网络下载到本地项目中对应的.venv文件夹内)

    我们可以通过sys.path 查看模块的查找顺序
"""

import time
import sys

print("程序开始执行")

sys_list = sys.path

print(sys_list)

print("---------------------------------------------------------------")

sys_list.append("C://Users//WHD//Desktop") # 不推荐

print(sys_list)

print("---------------------------------------------------------------")

sys_list.insert(0, "C://Users//WHD//Desktop//资料") #  不推荐

print(sys_list)



# time.sleep(1) #休眠1秒钟

print("程序执行完毕")

```



#### 1.6 __all__属性

```python
"""
    模块5
"""


__all__ = ["a" , "_b" , "_f1"]

a = 100
_b = 200

def _f1():
    print("_f1函数")


def f2():
    print("f2函数")
```

```python
"""
    通过import * 导入 module_5中的内容
"""

from module_5 import *

print(a)
print(_b) # 在原来没有指定__all__属性 _b不能被访问

_f1() # 在原来没有指定__all__属性 _f1不能被访问

# f2()
```

```python
"""
    全部导入 将不受__all__属性的影响
"""

import module_5 as m5

print(m5.a)
print(m5._b)

m5._f1()
m5.f2()


```

#### 1.7 name属性

```python
"""
    模块6
"""

print(1 + 2)

def f1():
    print("f1函数")

f1()
```

```python
"""
    每个模块都有一个__name__属性 在当前本(自己)模块中访问的时候 __name__属性的值为__main__
    在其他模块访问 __name__为被访问模块的模块名
"""

import module_7


if __name__ == '__main__':

    print(__name__)
    # print(module_7.__name__) #不推荐这样访问
    print("模块7中的输出语句")

    def f2():
        print("模块7中的f2函数")

    f2()
```

```python
"""
    导入模块6
"""

import module_6 as m6
import this  # The Zen Of Python
```

````python
"""
    测试导入 模块7
"""

import module_7

print(__name__)

print(module_7.__name__)
````

#### 1.8 dir()函数

```python
"""
    回顾我们之前查看模块 类 对象 对应的命名空间
        globals()
        类名.__dict__
        对象名.__dict__

    dir()函数用于列出指定的参数包含的内容 参数可以是模块 、类 、 对象

    强引用：普通的使用变量指向对象的方式  
    软引用：通过函数将变量指向对象的方式
    对于对象被垃圾回收 只关注强引用计数是否为0  不关注软引用  

    总结：dir()函数可以列出不仅是本类的 也包含继承自父类的内容
    __dict__只包含本类 或者 当前对象 包含的内容


"""
import weakref

import day09.demo6.module_6 as m6

print(dir(m6))


import time

print(dir(time))

print("*" * 100)

l1 = [1,2,3,4,5]

print(dir(l1))

print("*" * 100)

t1 = (1,2,3,4,5)

print(dir(t1))

print("*" * 100)

class Person:
    home = "earth"

    def __init__(self,name,age):
        self.name=name
        self.age=age

    def run(self):
        print(self.name, "在跑步")


print(dir(Person))

print("*" * 100)

print(Person.__dict__)

p1 = Person("赵四" , 20)
p2 = p1
# 此时 p1 和  p2 都指向同一个Person对象 那么表示此对象的强引用计数为2

p3 = weakref.ref(p1) # 软引用
p4 = weakref.ref(p1) # # 软引用

print("*" * 100)

print(dir(p1))

print("*" * 100)

print(p1.__dict__)

```



### 2. 包

> 包的概念：包用于将相关的模块组合在一起，便于管理和使用。
>
> 模块：将相关代码书写在同一个模块中，提高代码的耦合度。

#### 2.1 创建包 

创建包  右键 new python package 取名为 graphic

init.py文件

```python
# from . import circle
# from . import rectangle
```

circle.py

```python
"""
    圆形模块
"""


PI = 3.14

def area(radius):
    return PI * radius * radius

def perimeter(side):
    return 2 * PI * side
```

rectangle.py

```python
"""
    矩形模块
"""


def area(width, height):
    return width * height


def perimeter(width, height):
    return 2 * (width + height)

```

#### 2.1 全部导入

```python
"""
    在本模块中使用 graphic包中的内容
"""

import graphic as g # 全部导入

print(g.circle.area(10))

print(g.rectangle.area(10, 20))
print(g.rectangle.perimeter(10,10))





```

#### 2.2 局部导入

```python
"""
    局部导入 导入包中指定的个别模块
    局部导入不受__init__文件的影响：即使在__init__文件中没有书写 from . import xxx  也可以正常访问
"""

from graphic import circle as c

print(c.area(10))
print(c.perimeter(10))


```

#### 2.3 all属性

```python
# from . import circle
# from . import rectangle

__all__ = ["circle" ]
```

```python
"""
    测试 import * 的情况
    受限于 __init__.py文件中的 __all__属性 指定的内容可以访问 没指定的不能访问
    __all__ = ["circle" ]
"""


from graphic import *

print(circle.area(10))
print(circle.perimeter(10))

# print(rectangle.area(10,10)) # # 报错
# print(rectangle.perimeter(10,20)) # 报错


```



### 3. 打包并且安装自定义的包

* 通过pip install setuptools 
* 与包平级的位置创建setup.py 

````python
from setuptools import setup


setup(
    name = "graphic",
    version = "0.1",
    py_modules = ["graphic.circle" , "graphic.rectangle"],
)


````

* 打开终端 通过cd命令 切换到 setup.py所在的位置
* python setup.py build （构建并且检测查错误代码）
* python setup.py sdist （打包 打包后的压缩文件将保存在sdist文件夹内）
* 通过其他项目进行安装离线文件 graphic-0.1.tar.gz 即可
* pip install C://Users//WHD//Desktop//graphic-0.1.tar.gz



### 4. 可迭代对象

```python
"""
    哪些对象属于可迭代对象
    字符串 列表 元素 集合 字典

    Iterable 属于此类类型 即表示属于可迭代对象
    Iterator 属于此类类型 即表示属于迭代器对象
"""
from collections.abc import Iterable


print(isinstance("abc" , Iterable))
print(isinstance([1,2,3,4] , Iterable))
print(isinstance((1,2,3,4,5) , Iterable))
print(isinstance({1,2,3,4,5} , Iterable))
# Key必须为不可变类型
print(isinstance({1 : 1,2 : 2,3 : 3,4 : 4,5 : 5} , Iterable))

# 以上为可迭代对象

# 以下类型不是可迭代对象
print("*" * 100)
print(isinstance(11 , Iterable))
print(isinstance(True , Iterable))
print(isinstance(None , Iterable))
print(isinstance(1.5 , Iterable))


# for i in 100: # TypeError: 'int' object is not iterable
#     print(i)


```

### 5. 迭代器对象

```python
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

print(isinstance(gen_1 , Iterator))
```

### 6. iter和next函数

```python
"""
    鸭子多态：一类事物只要具备了某种事物所必备的特征 就可以称之为属于某种事物
    而不会强制要求有对应的类继承关系


    举例：一个事物具备了鸭子的行为 会游泳  会下蛋 会抓小鱼吃 等等

    为什么生成器也叫迭代器：因为按照Python中的鸭子多态思想 凡是具备iter() 和 next()
     这两个函数的对象 都属于迭代器对象

     iter() 函数 用于返回当前迭代器对象本身 return  self
     next() 函数 用于获取下一个元素

"""
from collections.abc import Iterator

print(isinstance(11, int))
print(isinstance(1.2, float))

gen_1 = (x for x in range(10))

print(isinstance(gen_1, Iterator))

print("-" * 100)

l1 = [1, 3, 5, 7, 9]

it_1 = iter(l1) # 获取当前可迭代对象的迭代器对象

print(next(it_1))
print(next(it_1))
print(next(it_1))
print(next(it_1))
print(next(it_1))
# print(next(it_1)) # StopIteration

for x in l1:
    print(x)

print("-" * 100)

s1 = "abcd"

it_2 = iter(s1)

print(next(it_2))
print(next(it_2))
print(next(it_2))
print(next(it_2))
# print(next(it_2)) # StopIteration
```

### 7. 自定义迭代器

```python
"""
    自定义迭代器
"""
from collections.abc import Iterable, Iterator


class MyIterator:
    def __init__(self, data):
        self.data = data # 用于接收用户传入的待遍历的数据
        self.index = 0 # 初始化下标为0 表示从第一个元素开始遍历

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            cur_item = self.data[self.index]
            self.index += 1
            return cur_item
        raise StopIteration


if __name__ == '__main__':
    l1 = [1,3,5,7,9]

    it1 = MyIterator(l1)

    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1)) # StopIteration


    print("判断是否属于迭代器：" , isinstance(it1,Iterator))
    print("判断是否属于可迭代对象：" , isinstance(it1,Iterable))

    for i in it1:
        print(i)

```

### 8. 生成器



#### 8.1 生成器回顾

```python
"""
    通过 "元组推导式" 创建出来的就属于生成器
"""
from collections.abc import Iterator, Iterable

gen_1 = (x for x in range(10))

print(gen_1) # __str__ 函数 <generator object <genexpr> at 0x0000015C78A05A80>
print(isinstance(gen_1,Iterator)) # True 生成器属于迭代器因为生成器也具备 iter和 next函数
print(isinstance(gen_1,Iterable)) # True   生成器也属于可迭代对象


for item in gen_1:
    print(item)
```



#### 8.2 生成器介绍

```python
"""
    生成器 属于懒加载式的可暂停函数   在函数中 通过yield关键字来暂停函数
    并且将yield关键字后边的值返回  等我们再次执行函数 将从上次暂停的位置继续往下执行

    懒加载 LazyLoad 表示并不会一开始就开辟空间，加载数据 而是等待我们真正使用数据的时候 再临时开辟空间 加载数据
"""

# l1 = ArrayList()  # 创建一个长度为10的数组  后续改进 将原来的直接创建长度为10的数组 改为了 初始化长度为0的数组


def f1():
    print("f1函数第1语句输出语句")
    yield 1
    print("f1函数第2语句输出语句")
    yield 2
    print("f1函数第3语句输出语句")
    yield 3
    print("f1函数第4语句输出语句")
    yield 4
    print("f1函数第5语句输出语句")
    yield 5


gen_1 = f1() # 生成器函数 调用并不会直接执行 而是会得到一个生成器对象

print(type(gen_1))

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
# print(next(gen_1)) # StopIteration

# for item in gen_1:
#     print(item)
```

#### 8.3 生成器按需取值

```python
"""
    生成器可以按需获取值 而 普通函数无法做到

    比如我们要获取1~100w之前的数值
"""


def f1():
    l1 = []
    for i in range(1000000000):
        l1.append(i)
    return l1


def f2():
    for i in range(10000000):
        yield i


# print(f1())


gen_1 = f2()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
```

#### 8.4 生成器生成无限序列

```python
"""
    生成器函数可以生成无限数据 而普通函数是不可以的
"""

def f1():
    i = 0
    while True:
        yield i
        i += 1

def f2():
    l1 = []
    i = 0
    while True:
        l1.append(i)
        i += 1
```

#### 8.5 打印斐波那契数列

```python
"""
    斐波那契数列
    0 1 1 2 3 5 8 11 19 30 ……
"""


def fibo():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


gen_1 = fibo()

print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))
```

