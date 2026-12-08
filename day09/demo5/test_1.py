"""
    通过import * 导入 module_5中的内容
"""

from module_5 import *

print(a)
print(_b) # 在原来没有指定__all__属性 _b不能被访问

_f1() # 在原来没有指定__all__属性 _f1不能被访问

# f2()