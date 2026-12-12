"""
    替换数字  根据对应的内容进行替换
"""

import re

msg = "i have 2 apples and 3 oranges"

d1 = {"1" : "one" , "2" : "two" , "3" : "three"}

def func(match : re.Match):
    return d1[match.group()]

new_msg = re.sub(r"\d" , func,msg)

print(new_msg)

print("*" * 100)


new_msg = re.sub(r"\d" , lambda match : d1[match.group()],msg)

print(new_msg)

print("*" * 100)

s1 = "a b c \t  d \t  e  \t  \t f  "

print(s1.replace(" ", ""))

print(re.sub(r"\s", "",s1))






