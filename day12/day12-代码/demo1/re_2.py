"""
    match()函数 从内容开头开始匹配 如果开头不满足指定正则的规则 直接返回None
    不再往后进行比对
"""

import re
s1 = "0123abc"
s2 = "abc0123"

result1 = re.match(r"\d+",s1)
print(result1.group() if result1 else "未匹配")


result2 = re.match(r"\d+",s2)
print(result2.group() if result2 else "未匹配")