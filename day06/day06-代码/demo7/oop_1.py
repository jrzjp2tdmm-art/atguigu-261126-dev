"""
    编写类 创建对象
    学生：
        属性-特征：姓名 年龄 身高 性别  学号 ……
        方法-行为：吃饭 睡觉 学习 运动

    类名：大写驼峰 每个单词首字母大写 其余字母小写

    self 表示当前对象 即当前代码中正在使用的对象  类似于Java中this

    我们书写在__init__函数中的 代码 属于动态的临时给当前对象添加属性

    f : field 字段 即属性 即实例变量  实例属性   instance variable
    m : method 方法

    实例：instance 对象

    isinstance 判断某个对象是否属于某个类的实例 类型的对象

"""

class Student:

    def __init__(self,name,age,height,sex ,stu_no):
        self.name=name
        self.age=age
        self.height=height
        self.sex = sex
        self.stu_no=stu_no


    def eat(self):
        print(f"{self.name}在吃饭")

    def study(self):
        print(f"{self.name}在学习")

    pass

s1 = Student("赵四" , 20 , 188,"男" ,"1001")

# 通过对象访问属性
# 格式 对象名.属性名

print(s1.name)
print(s1.age)
print(s1.height)
print(s1.sex)
print(s1.stu_no)

# 对象访问方法
# 格式  对象名.方法名
s1.eat()
s1.study()


s2 = Student("刘能" , 20 , 177,"男" ,"1002")

print(s2.name)
print(s2.age)
print(s2.height)
print(s2.sex)
print(s2.stu_no)
s2.eat()
s2.study()
