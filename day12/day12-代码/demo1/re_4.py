"""
    sub()函数 根据指定的规则替换内容
    内容清洗
"""

import re

text = "今天天气很差劲 垃圾 讨厌 不开心"


new_text = re.sub(r"垃圾|差劲|讨厌","**",text)

print(new_text)


print("*" * 100)

s1 = "价格100元 重量5KG"

print(re.sub(r"\d+", "【数字】", s1))

