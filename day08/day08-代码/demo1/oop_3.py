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
