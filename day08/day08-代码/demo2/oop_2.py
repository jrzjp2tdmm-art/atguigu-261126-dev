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


