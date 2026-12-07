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
m1.to_hospital_dog(p1)
m1.to_hospital_penguin(p1)
