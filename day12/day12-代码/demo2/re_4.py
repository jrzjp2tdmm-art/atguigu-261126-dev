"""
    匹配指定范围的数值
    需求：匹配 0 ~ 255之间是数值
"""

import re

nums = ["0", "9", "50", "100", "199", "200", "255", "256", "-1", "01", "001"]

pattern = r"^([1-9]?\d|1\d{2}|2[0-4]\d|25[0-5])$"

for num in nums:
    result = re.search(pattern,num)
    print(result.group() if result else "未匹配")

