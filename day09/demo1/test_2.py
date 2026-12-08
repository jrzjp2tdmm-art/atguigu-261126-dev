"""
    全部导入
    导入module_1  通过取别名的方式进行访问
"""

import module_1 as m1  # import 模块名 [as 别名]

print(m1._a)
print(m1.b)
print(m1.c)

m1._f1()
m1.f2()
m1.f3()