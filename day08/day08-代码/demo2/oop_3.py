"""
    多态案例 通过代码编写模拟学生使用电脑敲代码
"""
class Computer:
    def coding(self):
        print("使用电脑敲代码")

class Pad(Computer):
    def coding(self):
        print("使用平板电脑敲代码")

class Notebook(Computer):
    def coding(self):
        print("使用笔记本电脑敲代码")

class DeskComputer(Computer):
    def coding(self):
        print("使用台式电脑敲代码")

class Student:
    def study(self,computer : Computer):
        computer.coding()

s1 = Student()
pad = Pad()
notebook = Notebook()
desk_computer = DeskComputer()

s1.study(pad)
s1.study(notebook)
s1.study(desk_computer)




