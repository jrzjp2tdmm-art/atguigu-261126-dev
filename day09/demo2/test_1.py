"""
    在同一个模块中访问 位于不同模块 相同名称的内容
"""

import module_2  # 全部导入
import module_3  # 全部导入

print(module_2.a)
print(module_3.a)


print("_" * 100)

from module_2 import a as a1
from module_3 import a as a2

print(a1)
print(a2)

