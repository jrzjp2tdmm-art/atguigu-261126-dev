"""
    障碍物模块
"""
from bird import Bird, RedBird, YellowBird, BlueBird


class Obstacle:
    def __init__(self,name,strength):
        self.name = name
        self.strength = strength

    def be_attacked(self,bird : Bird):
        # 鸟对象使用技能
        bird.use_skill()
        damage = None
        if isinstance(bird , RedBird):
            damage = 80
        elif isinstance(bird , YellowBird):
            damage = 50
        elif isinstance(bird , BlueBird):
            damage = 30 * 3

        self.strength -= damage # 强度减去收到的攻击

        if self.strength <= 0:
            print(f"{self.name}被摧毁了")
        else:
            print(f"{self.name}收到了{damage}攻击，还剩下{self.strength}强度")



