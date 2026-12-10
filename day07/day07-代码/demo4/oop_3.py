"""
    编写代码实现封装 非标准写法(类似于Java中的写法)
    针对每一个属性 编写两个方法 分别用于
        取值:getter
        存值：setter

    目前这种写法 将原来的在init函数中 给对象添加属性 改为在 在setter函数中 添加属性   
"""


class Person:
    def __init__(self, name, age, sex):
        self.set_name(name)
        self.set_age(age)
        self.set_sex(sex)


    def set_name(self, name):
        self.name = name

    def get_name(self):
        return self.name

    def set_age(self, age):
        if 0 <= age <= 120:
            self.age = age
        else:
            print("输入的年龄不合法，必须在0~120之内，将使用默认值18")
            self.age = 18

    def get_age(self):
        return self.age

    def set_sex(self, sex):
        if sex == "男" or sex == "女":
            self.sex = sex
        else:
            print("输入的性别不合法，必须为男或者女，将使用默认性别：男")
            self.sex = "男"

    def get_sex(self):
        return self.sex


p1 = Person("赵四" , -999 , "你好")
print(p1.get_name())
print(p1.get_age())
print(p1.get_sex())
