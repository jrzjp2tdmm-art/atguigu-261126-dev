"""
    split() 分割内容  可以根据指定的正则表达式 分割内容
"""


import re

s1 = "1a1b1c1d1e1f"

print(s1.split("1")) # 使用字符串对象调用 字符串类中的函数 split()

s2 = "1a222b3333c4444d5555e6f"

print(re.split(r"\d+", s2))

s3 = "苹果,香蕉|葡萄;西瓜 橘子"

print(re.split(r"[,|; ]", s3))



