"""
    匹配单个字符
    \\w 匹配包括下划线的任何单词字符。类似但不等价于“[A-Za-z0-9_]”，这里的"单词"字符使用Unicode字符集。

    Python中的正则验证 默认是开启了Unicode规则的  单个字符校验

    re.A 表示使用ASCII进行检验
    re.U 表示使用Unicode进行校验  默认使用Unicode
"""

import re

text = "晚风掠过 A 座窗台，樱花随风飘落벚꽃，指尖翻过 Chapter 7，人间烟火，さようなら昨日，안녕하세요新的朝夕。"


result = re.findall(r"\w+",text)

print(result)