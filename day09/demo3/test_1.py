"""
    import * 这种方式表示导入全部内容 但是不包括_下划线开头的内容
"""

from module_4 import *

# print(_a) #  NameError: name '_a' is not defined
print(b)

# _f1() # NameError: name 'f1' is not defined
f2()