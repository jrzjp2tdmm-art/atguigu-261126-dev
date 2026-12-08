"""
    局部导入
    导入某个指定模块的一部分内容
    语法：from 模块名 import 内容名1 [as 别名],内容名1 [as 别名]
"""

from module_1 import _a,b,_f1,f2


print(_a)
print(b)
# print(c) #报错 NameError: name 'c' is not defined

_f1()
f2()
# f3()  # NameError: name 'f3' is not defined


