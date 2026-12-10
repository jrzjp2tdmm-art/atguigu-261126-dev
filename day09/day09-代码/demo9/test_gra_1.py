"""
    测试 import * 的情况
    受限于 __init__.py文件中的 __all__属性 指定的内容可以访问 没指定的不能访问
    __all__ = ["circle" ]
"""


from graphic import *

print(circle.area(10))
print(circle.perimeter(10))

# print(rectangle.area(10,10)) # # 报错
# print(rectangle.perimeter(10,20)) # 报错

