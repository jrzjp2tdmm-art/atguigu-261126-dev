"""
    测试模块
"""
from bird import YellowBird, BlueBird ,RedBird
from obstacle import Obstacle

if __name__ == "__main__":
    red_bird = RedBird("小红","红色", "火焰攻击")
    yellow_bird = YellowBird("小黄","黄色", "闪电攻击")
    blue_bird = BlueBird("小黄","蓝色", "巨烈攻击")

    ob1 = Obstacle("石头" , 100)
    ob2 = Obstacle("木桩" , 80)


    ob1.be_attacked(red_bird)
    ob1.be_attacked(yellow_bird)
    ob2.be_attacked(blue_bird)










