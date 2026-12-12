"""
    匹配手机号
"""

import re

test = [
    "13812345678abc",
    "1145681723900",
    "19912345678你好",
    "hello17138412356",
    "1234567890",
    "14752345673",
    "1800123456",
]

for phone in test:

    result = re.match(r"^1[3-9]\d{9}$", phone)
    print(result.group() if result else "不匹配")

print("*" * 100)

zip_codes = [
    "abc568923","451278" , "895623" , "114你好562" , "784512hello"
]

for zip_code in zip_codes:
    result = re.search(r"^\d{6}$" , zip_code)
    print(result.group() if result else "不匹配")
