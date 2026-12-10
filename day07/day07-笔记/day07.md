## day07

### 1. 函数的注释补充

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

print(f1.__annotations__)

print("-" * 100)

help(f1)


print(result)
```

### 2. 特殊函数

#### 2.1 repr函数

```python
"""
    __repr__函数
    返回当前对象的字符串表示形式  并且可以根据这个字符串重新生成一个对象

    父类中的__str__函数 默认调用本类的 __repr__函数   在object类中
    __str__函数的实现 其实是通过调用__repr__函数实现的
    fallback 在__str__中继续调用__repr__属于回退思想

    总结：当我们输出一个对象 默认调用此对象对应的__str__函数  如果本类有则直接调用 如果没有则从父类调用
    而父类中的 __str__函数 默认调用本类中的__repr__函数  所以 再次先检查子类中是否书写了 __repr__函数
    如果子类书写了 则调用子类的 否则调用父类的  
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # def __str__(self):
    #     # return f"Student(name = {self.name}, age = {self.age})" + super().__str__()
    #     return f"Student(name = {self.name}, age = {self.age})"

    def __repr__(self):
        return "子类中书写的__repr__函数"



s1 = Student("赵四",20)
print(s1)
print(s1.__str__())
print(s1.__repr__())
```

```python
"""
    __str__函数的作用 用于返回当前对象的字符串表示形式
    对字符串格式没有要求 以程序员可读性更强为主 不强制要求格式
    给人看的


    __repr__函数的作用 用于返回当前对象的字符串表示形式 对格式 有要求
    __repr__返回的字符串必须可以通过eval函数再次根据字符串生成一个对象
    给解释器看的 用于再反推生成对象

    ctrl + alt + V 生成变量接收表达式的值
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Student对象(名字={self.name},年龄={self.age})"

    def __repr__(self):
        return f"Student(name='{self.name}',age={self.age})"



s1 = Student("赵四", 20)
print(s1)
print(eval("2 + 3"))

print("------------------------------------------------------")

stu_str = s1.__repr__()

print(stu_str)

s2 = eval(stu_str)

print(s2,type(s2))


print(s1 is s2)

```

#### 2.2 getattribute函数

```python
"""
    回顾我们学过的特殊函数
    __init__ 对象创建将被自动执行
    __del__对象销毁将被自动执行
    __str__ 打印对象将自动执行
    __repr__ 打印对象将自动执行

    __getattribute__ 当我们访问一个属性将自动执行 属性拦截器
    表示如果要针对访问的某个属性做权限 限制等操作 可以书写在此函数中
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def __getattribute__(self,property_name):
        print(f"访问了{property_name}属性")
        return super().__getattribute__(property_name)


s1 = Student("赵四",20)
print(s1.name)
print(s1.age)
```

#### 2.3 new函数

```python
"""
    __new__函数 当我们创建对象 首先被执行的函数

    对象创建的过程：
        1.先执行__new__函数创建对象 此时创建的是一个没有任何属性的对象
        2.将第1步创建好的对象 通过参数的方式传入到__init__函数中
        3.在__init__函数中给对象动态的添加属性 并且赋值(加工对象)

    在Python中 所有的类都属于 type类型 包括object
    在Java中所有的类都属于Class类型

    在Python中只有底层C语言有权限 有能力 开辟空间创建对象

"""

class Student:
    @classmethod
    def __new__(cls : type,*args,**kwargs) :
        print("__new__函数执行，完成创建对象")
        return super().__new__(cls) # 继续调用父类的__new__函数  如果不调用父类的 则无法创建对象


    def __init__(self,name,age):
        print("__init__函数执行，开始加工对象")
        self.name = name
        self.age = age

s1 = Student("赵四", 20)
print(s1.name,s1.age)
```



### 3. 命名空间

```python
"""
    命名空间 本质是一个字典
    是以键值对的方式记录 模块 类 对象中包含了哪些信息
"""

class Student(object):

    home = "学校"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name}在吃饭")


a = 100

def f1():
    print("类之外的函数f1")


print("*********************************模块中包含的内容*********************************")

print(globals())

print("*********************************类中包含的内容*********************************")

print(Student.__dict__)

print("*********************************对象中包含的内容*********************************")

s1 = Student("赵四" , 20)

print(s1.__dict__)

```



### 4. 动态添加属性

```python
"""
    动态添加属性
"""

class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    pass

s1 = Student("赵四" , 20)
s1.height = 188
s1.sex = "男"

print(s1.__dict__)

print("*" * 100)

s2 = Student("广坤" , 25)
print(s2.__dict__)
```



### 5. 动态添加普通方法

```python
"""
    添加普通方法
    每个类将默认存在__init__函数 在没有显式书写的情况下  __init__是无参的
"""
class Person:
    pass


def study():
    print("学习的函数……")


p1 = Person()

# 这里也属于添加属性 只不过这个属性指向一个函数对象
p1.study_func = study

p1.study_func()

print(p1.__dict__)




```

### 6. 动态添加实例方法

```python
"""
    添加实例方法

    types.MethodType(函数对象,实例对象)函数 分别指定绑定的函数  和 对象
"""

import types

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


    pass
def study(self):
    print(f"学生的名字是{self.name}")
    print(f"学生的年龄是{self.age}")


s1 = Student("赵四", 20)

s1.study_func = types.MethodType(study,s1)

s1.study_func()

print(s1.__dict__)





```

### 7. 动态添加类方法、静态方法和类变量

```python
"""
    动态添加类方法和静态方法
"""

class Student:
    pass

@classmethod
def f1(cls):
    print("f1类方法")


@staticmethod
def f2():
    print("f2静态方法")

Student.f1_func = f1
Student.f1_func()

Student.f2_func = f2
Student.f2_func()

Student.home = "school"
print(Student.home)

print(Student.__dict__)





```

### 8. 删除属性和方法

```python
"""
    删除属性或者方法
"""

class Person:
    home = "earth"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(f"'{self.name}'{self.age}")

    def __str__(self):
        return f"Person (name='{self.name}' age={self.age})"


p1 = Person("赵四", 20)

print(p1)

del p1.name

# print(p1) # AttributeError: 'Person' object has no attribute 'name'

print(p1.__dict__)

print(Person.home)

del Person.home

# print(Person.home) # AttributeError: type object 'Person' has no attribute 'home'

# del Person.show   # 虽然属于实例级别的 但是书写在类中 依然要通过类删除

print("*******************删除show函数之前打印类的字典*************************")

print(Person.__dict__)

delattr(Person,"show")  # 和上方的效果

print("*******************删除show函数之后打印类的字典*************************")

print(Person.__dict__)
```

### 9. slots变量

````python
"""
    __slots__ 变量 特殊变量 用于限制类中可以存在哪些内容
    书写在__slots__变量中是内容可以存在 没有书写的不能存在
"""

class Person:
    __slots__ = ['name', 'age' , 'eat']

    pass

def eat_func():
    print("eat")

p1 = Person()
p1.name = "赵四"
p1.age = 20

print(p1.name)
print(p1.age)

p1.eat = eat_func
p1.eat()

# # 报错 AttributeError: 'Person' object has no attribute 'sex' and no __dict__ for setting new attributes
# p1.sex = "赵四"

````

### 10. 类方法实例方法和静态方法调用相关

```python
"""
    实例方法 ： 可以访问任何内容
"""


class Person:

    class_variable = "类变量"

    def __init__(self, name):
        self.name = name

    def instance_method1(self):
        print(f"通过实例方法访问实例变量：{self.name}")
        print(f"通过实例方法访问类变量：{Person.class_variable}")
        print(f"通过实例方法访问类变量：{self.class_variable}")
        Person.class_method1()
        Person.static_method1()
        self.instance_method2()

    def instance_method2(self):
        print("实例函数instance_method2")

    @classmethod
    def class_method1(cls):
        print("类中的类方法1")

    @classmethod
    def class_method2(cls):
        print("类中的类方法2")

    @staticmethod
    def static_method1():
        print("类中的静态方法1")

    @staticmethod
    def static_method2():
        print("类中的静态方法1")


p1 = Person("赵四")
p1.instance_method1()
```



````python
"""

    类方法 : 可以直接访问类相关的内容(类变量 类方法 ， 和静态方法 ) 不能直接访问实例相关的 必须先创建对象

"""


class Person:

    class_variable = "类变量"

    def __init__(self, name):
        self.name = name

    def instance_method1(self):
        print("实例函数instance_method1")

    def instance_method2(self):
        print("实例函数instance_method2")

    @classmethod
    def class_method1(cls: type):
        print(cls.class_variable)
        print(Person.class_variable)

        # print(cls.name) # 不能直接访问
        #Person()
        p1 = cls("赵四")
        print(p1.name)
        # Person.class_method2()
        cls.class_method2()
        print("类中的类方法1")
        cls.static_method1()

    @classmethod
    def class_method2(cls):
        print("类中的类方法2")

    @staticmethod
    def static_method1():
        print("类中的静态方法1")

    @staticmethod
    def static_method2():
        print("类中的静态方法1")


Person.class_method1()

````

```python
"""

    静态方法：可以直接访问类相关的内容(类变量 类方法 ， 和静态方法 ) 不能直接访问实例相关的 必须先创建对象

    与类方法的区别：类方法自带一个类参数 cls  而静态方法没有

"""


class Person:

    class_variable = "类变量"

    def __init__(self, name):
        self.name = name

    def instance_method1(self):
        print("实例函数instance_method1")

    def instance_method2(self):
        print("实例函数instance_method2")

    @classmethod
    def class_method1(cls: type):
        print("类中的类方法1")

    @classmethod
    def class_method2(cls):
        print("类中的类方法2")

    @staticmethod
    def static_method1():
        Person.static_method2()
        Person.class_method1()
        print(Person.class_variable)
        p1 = Person("赵四")
        print(p1.name)
        print("类中的静态方法1")

    @staticmethod
    def static_method2():
        print("类中的静态方法1")


Person.static_method1()

```

### 11. 封装

#### 11.1 封装介绍

```python
"""
    封装 面向对象三大特征之一

    封装思想：将类内部的信息(属性) 隐藏起来 不让外部直接访问 而是通过提供好的方法 实现对属性访问

    赋值：setter函数
    取值：getter函数

    属性私有：隐藏起来
    方法公开：提供公开的方法用于属性的访问



"""

class Person:
    def __init__(self, name,age,sex):
        self.name = name
        self.age = age
        self.sex = sex


p1 = Person("abc" , -666,"你好")

print(p1.name)
print(p1.age)
print(p1.sex)
```

#### 11.2 python中的属性隐藏机制

```python
"""
    属性私有：隐藏起来
        方式1：在属性名之前加上一个下划线
        方式2：在属性名之前加上两个下划线 这种方式Python会将我们的属性名改变 _类名__属性名

    Python PEP8 开发规范 以单下户线开头的内容 表示私有的内容 不允许在程序直接访问

"""

class Person:
    def __init__(self, name,age,sex):
        self.name = name
        self._age = age
        self.__sex = sex

p1 = Person("abc" , -666,"你好")

print(p1.name)
print(p1._age)
print(p1._Person__sex)
```

#### 11.3 非标准实现封装

```python
"""
    编写代码实现封装 非标准写法(类似于Java中的写法)
    针对每一个属性 编写两个方法 分别用于
        取值:getter
        存值：setter

    目前这种写法 将原来的在init函数中 给对象添加属性 改为在 在setter函数中 添加属性   
"""


class Person:
    def __init__(self, name, age, sex):
        self.set_name(name)
        self.set_age(age)
        self.set_sex(sex)


    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def set_age(self, age):
        if 0 <= age <= 120:
            self.age = age
        else:
            print("输入的年龄不合法，必须在0~120之内，将使用默认值18")
            self.age = 18

    def get_age(self):
        return self.age

    def set_sex(self, sex):
        if sex == "男" or sex == "女":
            self.sex = sex
        else:
            print("输入的性别不合法，必须为男或者女，将使用默认性别：男")
            self.sex = "男"

    def get_sex(self):
        return self.sex


p1 = Person("赵四" , -999 , "你好")
print(p1.get_name())
print(p1.get_age())
print(p1.get_sex())

```

#### 11.4 封装相关的装饰器

```python
"""
    封装相关的两个装饰器
    @property    用于修饰获取属性值的方法
    @属性名.setter  用于修饰设置属性值的方法

    以上两个装饰器 修饰了对应的方法之后 可以使得此方法 以属性的方式进行访问
"""

class Test:
    @property
    def name(self):
        return "获取name属性的值"

    @name.setter
    def name(self,name):
        print(name , "name属性对应的setter函数执行了")


t1 = Test()
print(t1.name)

t1.name = "abc"



```

#### 11.5 封装标准实现

```python
"""
    封装实现 Python标准写法
    Python中的封装 非必要不写
"""


class Person:
    def __init__(self, name, age, sex):
        self.name = name
        self.age = age
        self.sex = sex

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self,name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            print("年龄范围不合法，使用默认值18")
            self.__age = 18

    @property
    def sex(self):
        return self.__sex

    @sex.setter
    def sex(self,sex):
        if sex == "男" or sex == "女":
            self.__sex = sex
        else:
            print("性别错误，使用默认值男")
            self.__sex = "男"


p1 = Person("赵四", 888, "abc")

print(p1.name)
print(p1.age)
print(p1.sex)


print("_" * 100)

p1.name = "大拿"
p1.age = 20
p1.sex = "女"

print(p1.name)
print(p1.age)
print(p1.sex)



```

#### 11.6 封装容易出现的错误

```python
"""
    封装实现 Python标准写法

    Python中的封装 非必要不写

"""


class Person:
    def __init__(self, name, age, sex):
        self.name = name
        self.age = age
        self.sex = sex

    @property
    def name(self):
        return self.name  # 无穷递归

    @name.setter
    def name(self,name):
        self.__name = name



p1 = Person("赵四", 888, "abc")

print(p1.name)



```



### 12. 继承

> 代码存在的问题：冗余 多个类中存在相同的属性 和 方法

```python
"""
    宠物系统

"""

class Dog:
    """
     Dog 类
        属性：名字 亲密值 健康值 品种
        行为：打印狗狗信息
    """
    def __init__(self,name,love,health,strain):
        self.name = name
        self.love = love
        self.health = health
        self.strain = strain

    def print(self):
        print(f"狗狗的名字是{self.name}")
        print(f"狗狗的亲密值是{self.love}")
        print(f"狗狗的健康值是{self.health}")
        print(f"狗狗的品种是{self.strain}")


class Penguin:
    """
        企鹅类
        属性：名字 亲密值 健康值 性别
        行为：打印企鹅信息
    """
    def __init__(self,name,love,health,sex):
        self.name = name
        self.love = love
        self.health = health
        self.sex = sex

    def print(self):
        print(f"企鹅的名字是{self.name}")
        print(f"企鹅的亲密值是{self.love}")
        print(f"企鹅的健康值是{self.health}")
        print(f"企鹅的性别是{self.sex}")




```

> 使用继承优化

````python
"""
    继承
    子类继承父类 子类与父类是is-a的关系 即子类是父类  表示子类属于父类描述的这一大范围
    父类中书写各个子类共同拥有的信息
    子类中书写各个子类独有的信息
"""


class Pet:
    def __init__(self, name, love, health):
        self.name = name
        self.love = love
        self.health = health

    def print(self):
        print(f"宠物的名字是{self.name}")
        print(f"宠物的亲密值是{self.love}")
        print(f"宠物的健康值是{self.health}")


class Dog(Pet):
    """
     Dog 类
        属性：名字 亲密值 健康值 品种
        行为：打印狗狗信息
    """

    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain


class Penguin(Pet):
    """
        企鹅类
        属性：名字 亲密值 健康值 性别
        行为：打印企鹅信息
    """

    def __init__(self, sex):
        self.sex = sex


d1 = Dog("金毛","大黄" , 100 , 100)
print(d1.strain)
print(d1.name)
print(d1.love)
print(d1.health)

d1.print()

````



### 13. 单继承下的MRO机制

```python
"""
    单继承下的  MRO Method Resolution Order  机制
    当存在继承关系 我们调用某一个方法 先从子类找 找到则直接调用 找不到从父类中查找
    直到找到为止
"""


class Animal:
    # def __str__(self):
    #     return "Animal类中的__str__函数"
    pass


class Pet(Animal):
    # def __str__(self):
    #     return "Pet类中的__str__函数"
    pass


class Dog(Pet):
    # def __str__(self):
    #     return "Dog类中的__str__函数"
    pass


d1 = Dog()
print(d1)

```

### 14. 多继承下的MRO机制

```python
"""
    多继承下的MRO
    Python是支持多继承的 即一个类支持拥有多个平级的父类
"""

class Person:
    def __str__(self):
        return "Person类中的__str__"
    pass

class YellowPerson(Person):
    # def __str__(self):
    #     return "YellowPerson类中的__str__"
    pass

class BlackRack(Person):
    def __str__(self):
        return "BlackRack类中的__str__"

class WhiteRace(Person):
    def __str__(self):
        return "WhiteRace类中的__str__"

class Chines(Person):
    # def __str__(self):
    #     return "Chines类中的__str__"
    pass

class Student(Chines, YellowPerson):
    # def __str__(self):
    #     return "Student类中的__str__"
    pass

s1 = Student()
print(s1)
```



### 15. 分析

> 为什么在object类中存在很多魔法函数 比如  str repr  init del 等等 
>
> 从父类的角度，将子类共性的行为抽取出来，便于子类复用
>
> 从子类的角度，可以选择性地对父类中的行为进行重写或则直接使用父类的行为。有利于复用或者扩展。

