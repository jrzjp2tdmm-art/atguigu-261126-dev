"""
    编写小鸟父类 和 其三个子类
"""

class Bird:
    def __init__(self, name, color , skill):
        self.name = name
        self.color = color
        self.skill = skill

    def fly(self):
        print(f"{self.name}在飞翔")

    def call(self):
        print(f"{self.name}在发出叫声")

    def use_skill(self):
        print(f"{self.name}使用{self.skill}技能")

class RedBird(Bird):
    def __init__(self, name, color , skill):
        super().__init__(name, color, skill)

    def fly(self):
        super().fly()
        print(f"红火快速的向前飞行")

    def call(self):
        print(f"{self.name}发出jijiji的叫声")

class YellowBird(Bird):
    def __init__(self, name, color , skill):
        super().__init__(name,color,skill)

    def fly(self):
        super().fly()
        print(f"{self.name}飞速的向前飞行")

    def call(self):
        print(f"{self.name}发出gagaga的叫声")

class BlueBird(Bird):
    def __init__(self, name, color , skill):
        super().__init__(name, color, skill)

    def fly(self):
        super().fly()
        print(f"{self.name}疾速的向前飞行")

    def call(self):
        print(f"{self.name}发出wuyawuya的叫声")
