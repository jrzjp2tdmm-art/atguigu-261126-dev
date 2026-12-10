"""
    全部导入 将不受__all__属性的影响
"""

import module_5 as m5

print(m5.a)
print(m5._b)

m5._f1()
m5.f2()

