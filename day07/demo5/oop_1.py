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



