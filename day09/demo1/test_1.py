"""
    使用module_1模块的内容
"""

import module_1 # 全部导入

print(module_1._a)  # Access to a protected member _a of a module  不推荐访问 但是不报错
print(module_1.b)
print(module_1.c)

module_1._f1()  # Access to a protected member _a of a module  不推荐访问 但是不报错
module_1.f2()
module_1.f3()
