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
