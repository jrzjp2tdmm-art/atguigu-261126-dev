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
