"""
    findall()函数 查找指定内容中所有满足要求的字符串
    返回一个列表  如果没有任何匹配的内容返回一个空列表
"""

import re

text = "姓名：赵四   电话：15678458956   备用：15889562356  邮箱：zs@163.com"

phones = re.findall(r"1[3-9]\d{9}",text)

print(phones)

print("*" * 100)

text = "姓名：Tony   电话：15678458956   备用：15889562356  邮箱：zs@163.com"

words = re.findall(r"[a-zA-Z]+",text)

print(words)

print("*" * 100)

text = "姓名：Tony   电话：15678458956   备用：15889562356  邮箱：zs@163.com"

# 4e00 19968  9fa5 40869
words = re.findall(r"[\u4e00-\u9fa5]+",text)

print(words)