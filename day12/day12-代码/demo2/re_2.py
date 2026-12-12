"""
    匹配邮箱
"""
import re

emails = [
    "example@example.com",
    "user.name@subdomain.example.co",
    "username@.com",
    "@missingusername.com",
    "-dasd@qq.com",
]

pattern = r"^[\w!#$%&'*+/=?^`{|}~.-]+@[\w!#$%&'*+/=?^`{|}~.-]+\.[a-zA-Z]{2,}$"


for email in emails:
    result = re.search(pattern, email)
    print(result.group() if result else "未匹配")


print("*" * 100)

str_list = [ "+-/,." , "+-/"]

for s in str_list:
    result = re.search(r"^[+/-]+$" , s)

    print(result.group() if result else "不匹配")


