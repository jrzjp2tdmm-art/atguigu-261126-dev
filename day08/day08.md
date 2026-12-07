## day08

### 1. 方法重写

```python
"""
   完善宠物信息打印方式1：在子类中新增打印独有信息的行为
   在实际调用的时候  通过调用父类 以及 子类方法的方式 实现组合的效果

   缺点：调用过程太啰嗦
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
    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain

    def print_dog(self):
        print(f"狗狗的品种是{self.strain}")

class Penguin(Pet):
    def __init__(self, sex,name,health,love):
        self.sex = sex
        super().__init__(name, love, health)


    def print_penguin(self):
        print(f"企鹅的性别是{self.sex}")



d1 = Dog("金毛","大黄" , 100 , 100)
d1.print() # 打印3个属性
d1.print_dog() # 打印1个属性




print("*" * 100)

p1 = Penguin("雌性", "大白", 100, 100)
p1.print()
p1.print_penguin()

```

```python
"""
   完善宠物信息打印方式2：在子类中新增打印独有信息的函数中  直接调用父类的打印方法
   实现打印所有信息

   缺点：如果每个子类都单独书写了一个 新的不同名称的打印的函数 那么随着后续宠物子类的增多
   这样的函数会更多  会导致程序结构较为混乱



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
    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain

    def print_dog(self):
        super().print()
        print(f"狗狗的品种是{self.strain}")

class Penguin(Pet):
    def __init__(self, sex,name,health,love):
        self.sex = sex
        super().__init__(name, love, health)


    def print_penguin(self):
        super().print()
        print(f"企鹅的性别是{self.sex}")



d1 = Dog("金毛","大黄" , 100 , 100)
d1.print_dog() # 打印1个属性


print("*" * 100)

p1 = Penguin("雌性", "大白", 100, 100)
p1.print_penguin()

```

```python
"""
   完善宠物信息打印方式3：在子类中书写和父类同名同参的打印方法  (方法重写)
   继续在方法中调用父类中的方法 实现组合 效果

   方法重写：Method Override 同名同参  子类中书写和父类中同名并且参数也相同的函数 就属于方法重写
   返回值没有要求 但是推荐也是一样的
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
    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain

    def print(self):
        print(f"狗狗的品种是{self.strain}")
        super().print()

class Penguin(Pet):
    def __init__(self, sex,name,health,love):
        self.sex = sex
        super().__init__(name, love, health)


    def print(self):
        super().print()
        print(f"企鹅的性别是{self.sex}")



d1 = Dog("金毛","大黄" , 100 , 100)
d1.print()



print("*" * 100)

p1 = Penguin("雌性", "大白", 100, 100)
p1.print()

```

### 2. 多态

#### 2.1 宠物看病-非多态

```python
"""
    多态 ： 同一个事物(动作) 不同的环境 产生不同的结果

    使用多态的前提：必须有方法重写
    方法重写的前提：继承

    需求：给宠物系统新增宠物看病的行为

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

    def cure(self):
        print(f"{self.name}去宠物医院看病")

class Dog(Pet):
    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain

    def print(self):
        print(f"狗狗的品种是{self.strain}")
        super().print()

    def cure(self):
        print(f"狗狗看病，吃药，健康值恢复了")
        self.health = 100


class Penguin(Pet):
    def __init__(self, sex,name,love,health):
        self.sex = sex
        super().__init__(name, love, health)


    def print(self):
        super().print()
        print(f"企鹅的性别是{self.sex}")


    def cure(self):
        print("企鹅看病，打针，健康值恢复")
        self.health = 100

class Master:
    """
        属性：姓名 年龄 身高 …… 省略不写
        方法：带宠物去医院
    """

    def __init__(self, name):
        self.name = name

    def to_hospital_dog(self,dog : Dog):
        print(self.name + "带着宠物去看病")
        dog.cure()

    def to_hospital_penguin(self,penguin : Penguin):
        print(self.name + "带着宠物去看病")
        penguin.cure()




    # 以上代码 通过编写两个函数实现了给两种不同从宠物子类实现 宠物看病的行为
    # 如果后续有更多的宠物子类 还需要继续编写更多的方法 实现给新的宠物看病
    # 这样的做法 不符合开闭原则：对扩展开放 对修改源代码关闭
    #软件设计七大原则

    # 所以我们应该编写一个方法 实现给所有的(现存的和未来新增的)宠物看病

m1 = Master("赵四")

d1 = Dog("金毛","大黄" , 100 , 50)
p1 = Penguin("雌性", "大白", 100, 50)

m1.to_hospital_dog(d1)
m1.to_hospital_penguin(p1)

```

#### 2.2 宠物看病-多态

```python
"""
    多态 ： 同一个事物(动作，方法) 不同的环境(实参) 产生不同的结果

    使用多态的前提：必须有方法重写
    方法重写的前提：继承

    需求：给宠物系统新增宠物看病的行为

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

    def cure(self):
        print(f"{self.name}去宠物医院看病")

class Dog(Pet):
    def __init__(self, strain, name, love, health):
        super().__init__(name, love, health)
        self.strain = strain

    def print(self):
        print(f"狗狗的品种是{self.strain}")
        super().print()

    def cure(self):
        print(f"狗狗看病，吃药，健康值恢复了")
        self.health = 100


class Penguin(Pet):
    def __init__(self, sex,name,love,health):
        self.sex = sex
        super().__init__(name, love, health)


    def print(self):
        super().print()
        print(f"企鹅的性别是{self.sex}")


    def cure(self):
        print("企鹅看病，打针，健康值恢复")
        self.health = 100


class Cat(Pet):
    def __init__(self, name, love, health , fur_color):
        super().__init__(name, love, health)
        self.fur_color = fur_color

    def cure(self):
        print("猫咪看病，疗养，健康值恢复")
        self.health = 100

class Master:
    """
        属性：姓名 年龄 身高 …… 省略不写
        方法：带宠物去医院
    """

    def __init__(self, name):
        self.name = name

    def to_hospital_pet(self,pet : Pet):
        pet.cure()  # 这里将根据实际传入的子类 调用具体的子类重写父类中的 cure方法





m1 = Master("赵四")

d1 = Dog("金毛","大黄" , 100 , 50)
p1 = Penguin("雌性", "大白", 100, 50)
c1 = Cat("小红", 100, 20, "绿色")

m1.to_hospital_pet(d1)
print(d1.health)
m1.to_hospital_pet(p1)
print(p1.health)

m1.to_hospital_pet(c1)
print(c1.health)



```



#### 2.3 多态案例

```python
"""
    多态案例 通过代码编写模拟学生使用电脑敲代码
"""
class Computer:
    def coding(self):
        print("使用电脑敲代码")

class Pad(Computer):
    def coding(self):
        print("使用平板电脑敲代码")

class Notebook(Computer):
    def coding(self):
        print("使用笔记本电脑敲代码")

class DeskComputer(Computer):
    def coding(self):
        print("使用台式电脑敲代码")

class Student:
    def study(self,computer : Computer):
        computer.coding()

s1 = Student()
pad = Pad()
notebook = Notebook()
desk_computer = DeskComputer()

s1.study(pad)
s1.study(notebook)
s1.study(desk_computer)





```

## 异常

### 1. 回顾我们之前接触到异常

* TypeError 类型错误   举例： int([1,2,3,4])
* NameError 名字错误 举例：必须未声明直接访问某个变量
* ValueEoor 值错误   举例：int("abc") 
* SyntaxError 语法错误 举例：比如少些了括号 
* RecursionError 递归错误 举例：无穷递归 没有出口
* KeyError 键错误  举例：访问了不存在的键
* IndexError 下标错误 举例 ：访问了不存在的下标
* ……



### 2. 异常介绍

> 每个异常本质是一个类，所有的异常都继承了异常的顶级父类BaseException 
>
> BaseException直接子类为Exception ， 我们所接触到的很多异常都直接继承Exception

* BaseException 异常顶级父类
  * Exception
    * TypeError 类型错误   举例： int([1,2,3,4])
    * NameError 名字错误 举例：必须未声明直接访问某个变量
    * ValueEoor 值错误   举例：int("abc") 
    * SyntaxError 语法错误 举例：比如少些了括号 
    * RecursionError 递归错误 举例：无穷递归 没有出口
    * KeyError 键错误  举例：访问了不存在的键
    * IndexError 下标错误 举例 ：访问了不存在的下标

### 3. 处理异常

> 我们所谓的处理异常，并不是将异常给规避掉，有些异常是无法规避的，所以我们是通过Python提供的关键字处理异常
>
> 而非规避异常。

以下代码中会存在一些无法规避的异常 

```python
"""
    异常场景举例
"""

num1 = int(input("请输入一个被除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'

num2 = int(input("请输入一个除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'

print(num1 / num2) # 10 / 0 ZeroDivisionError: division by zero

print("程序结束")
```

### 4. try-except处理异常

#### 4.1 处理单个异常

```python
"""
    处理异常相关的关键字
    try  ： 用于将有可能出错的代码 书写在try结构中
    except ：用于捕获异常
        如果出现的异常和except指定的异常类型相同 则会被捕获 将执行except结构中的代码 然后再继续执行

    try不能使用 组合有以下几种
        try-except
        try-except-finally
        try-except-else
        try-finally

    直接输出对象 将调用此对象对应的 __str__魔法函数
    顶级父类中的默认实现 为 类型  + 地址值(十六进制)
    说明异常类对__str__魔法函数进行了重写
"""

try:
    num1 = int(input("请输入一个被除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'
    num2 = int(input("请输入一个除数\n")) # ValueError: invalid literal for int() with base 10: 'abc'
    print(num1 / num2) # 10 / 0 ZeroDivisionError: division by zero
except ValueError as e:
   print("except结构中捕获到了异常" , e) # except结构中捕获到了异常 invalid literal for int() with base 10: 'abc'

print("程序结束")
```

#### 4.2 处理多个异常

```python
"""
    如果代码中会存在多种异常 我们可以通过书写多个except结构的方式 处理多种异常
    except的数量没有限制
"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except ValueError as e:
   print("except结构中捕获到了异常" , e)
except ZeroDivisionError as e:
    print("except结构中捕获到了异常", e)


print("程序结束")
```

```python
"""
    因为所有的异常类 都继承自Exception
    所以我们还可以直接在except关键字后 直接书写Exception
    用于处理所有的异常

    但是实际工作 不推荐这么做 因为这样的书写方法 代码可读性较差



"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except Exception as e:
   print("except结构中捕获到了异常" , e)

print("程序结束")
```

````python
"""
    如果要书写多个except处理多种异常
    注意：先写子类 后写父类


"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except ValueError as e:
    print(e)
except ZeroDivisionError as e:
    print(e)
except Exception as e:
   print("except结构中捕获到了异常" , e)

print("程序结束")
````

```python
"""
    书写多个except处理多种异常的简化写法 (语法糖)

"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    print(num1 / num2)
except (ValueError , ZeroDivisionError , Exception) as e:
    print(e)

print("程序结束")
```

### 5. try-except-else处理异常

```python
"""
    try-except-else
    else在异常处理中 表示try结构内的代码 没有出现异常 则将执行的代码
"""
try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    result = num1 / num2
except (ValueError,ZeroDivisionError) as e:
    print(e)
else:
    print("{0} / {1} = {2}".format(num1, num2, result))


print("程序结束")
```

### 6. finally处理异常

```python
"""
    finally 关键字
    表示不管try结构是否出现了异常 以及 异常是否被except捕获到 都将执行的代码
    finally 不执行的唯一情况：在执行到finally之前 结束Python进程
    因为finally的特点：所以我们通常会将一些必要收尾操作 书写在finally中
    比如关闭各种资源 IO流资源  线程池资源 数据库连接池
"""

try:
    num1 = int(input("请输入一个被除数\n"))
    num2 = int(input("请输入一个除数\n"))
    result = num1 / num2
    int([1,2,3])
except (ValueError, ZeroDivisionError) as e:
    print(e)
else:
    print("{0} / {1} = {2}".format(num1, num2, result))
finally:
    print("程序结束")

```

```python
"""
    使用finally关闭IO流资源
    书写在finally中的关闭资源操作 除了可以保证顺利的关闭之外 可以提高代码的可读性
"""


try:
    writer = open("a.txt","wt")

    writer.write("世界你好 hello world 6666")

    print(10 / 0)
except ValueError as e:
    print(e)
finally:
    print("执行finally中的关闭操作")
    writer.close()



```

```python
"""
    try-finally 不对异常做处理
"""

try:
    writer = open("a.txt","wt")

    writer.write("世界你好 hello world 6666")
    print(10 / 0)
finally:
    print("执行finally中的关闭操作")
    writer.close()

```

### 7. raise处理异常

```python
"""
    raise用于主动抛出异常  对应Java中的throw 关键字

    健壮性：
"""


def get_sum(a, b):
    if isinstance(a , (int,float)) and isinstance(b , (int,float)):
        return a + b
    raise Exception("a或者b的类型不正确")


print(get_sum(1, 2))
print(get_sum(1.2, 2))
print(get_sum("abc", 2))

```

```python
"""
    结合封装使用raise关键字抛出异常
"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            raise Exception("年龄不合法，必须在0~120之间")

try:
    p1 = Person("赵四" , 300)
except Exception as e:
    print(e)
finally:
    print("程序结束")

```



### 8. assert处理异常

```python
"""
    assert 断言 用于判定某个条件是否成立 如果成立 则程序继续执行
    如果不成立Python解释器将会自动 创建一个AssertionError对象 并且抛出
"""

def get_sum(num1, num2):
    assert isinstance(num1 , (int , float)) and isinstance(num2 , (int , float)) , "num1或者num2类型错误"
    return num1 + num2


print(get_sum(1, 2))
print(get_sum(1, 2.1))
print(get_sum(1, 2.1))

print("-" * 100)

def add(num1,num2):
    assert isinstance(num1,(int,float)) , "num1类型错误"
    assert isinstance(num2,(int,float)) , "num2类型错误"
    return num1 + num2


print(add(1, 2))
print(add(1, "2.1"))
```



### 9. 自定义异常

> 当Python提供的异常 不能满足我们的开发需求 我们就需要自定义异常了
> 自定义异常的步骤
> ​    编写类继承异常父类即可  可以根据需求细化具体属于哪个异常类的子类
>
> 要求：异常类名必须以Error结尾  延续Python官方代码的书写习惯

```python
"""
    当Python提供的异常 不能满足我们的开发需求 我们就需要自定义异常了
    自定义异常的步骤
        编写类继承异常父类即可  可以根据需求细化具体属于哪个异常类的子类

    要求：异常类名
"""

class AgeError(ValueError):
    pass


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):
        self.__name = name

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if 0 <= age <= 120:
            self.__age = age
        else:
            raise AgeError("年龄不合法，必须在0~120之间")

p1 = Person("赵四" , 300)
```

### 10. 异常的传递机制

```python
"""
    异常的传递机制
    如果在try-except结构存在嵌套关系  内层出现了异常 先由内层的except捕获处理
    如果捕获到了 则直接处理 如果捕获不到向外传递 直到处理完成 或者 嵌套层级结束
"""
try:
    try:
        try:
            print(10 / 0)
        except ZeroDivisionError  as e:
            print("最内层通过 ZeroDivisionError 来处理" , e)
    except TypeError as e:
        print("中间层通过TypeError来处理" , e)
except ValueError as e:
    print("最外层通过ValueError来处理", e)

print("程序结束")


```

### 11.with关键字

```python
"""
    with关键字属于语法糖 用于简化我们关闭资源的比较啰嗦的样板代码
"""

# writer = open("a.txt","wt")
#
# writer.close()

with open("a.txt","wt") as writer:
    writer.write("hello1")
    writer.write("hello2")
    writer.write("hello3")
    writer.write("hello4")
```





