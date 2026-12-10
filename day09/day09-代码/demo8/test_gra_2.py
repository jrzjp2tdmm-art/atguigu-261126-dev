"""
    局部导入 导入包中指定的个别模块
    局部导入不受__init__文件的影响：即使在__init__文件中没有书写 from . import xxx  也可以正常访问
"""

from graphic import circle as c

print(c.area(10))
print(c.perimeter(10))

