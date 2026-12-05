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
