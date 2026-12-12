"""
    search()函数
    查找整个字符串 返回第一个与指定规则匹配的内容
    如果匹配到：返回re.Match对象
    如果没有匹配到： 则返回None

    pattern : 模板 即正则
"""

import re

s1 = "价格九十九元   库存100件"


result = re.search(r"\d+",s1)

print(result)
print(result.group() if result else None) #group()函数 返回匹配到的内容

print("*" * 100)

result1 = re.search(r"[0-9]+",s1)
print(result1)
print(result1.group() if result1 else None)

print("*" * 100)

result1 = re.search(r"[0-9]{1,}",s1)
print(result1)
print(result1.group() if result1 else None)

