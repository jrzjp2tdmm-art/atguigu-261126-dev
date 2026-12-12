## day12 正则表达式

### 1. 介绍

### 2. search函数

```python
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


```

### 3. match函数

```python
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
```

### 4. findall函数

```python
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
```



### 5. sub函数

```python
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


```

### 6. 匹配手机号和邮编

```python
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

```



### 7. 匹配邮箱

```python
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



```

### 8. 匹配单个字符

```python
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
```

### 9. 匹配指定范围的数值

```python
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
```



### 10. 匹配网址

```python
"""
    匹配域名
"""

import re

urls = """<link rel="alternate" hreflang="zh" href="https://zh.wikipedia.org/wiki/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hans" href="https://zh.wikipedia.org/zh-hans/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hans-CN" href="https://zh.wikipedia.org/zh-cn/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hans-MY" href="https://zh.wikipedia.org/zh-my/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hans-SG" href="https://zh.wikipedia.org/zh-sg/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hant" href="https://zh.wikipedia.org/zh-hant/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hant-HK" href="https://zh.wikipedia.org/zh-hk/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hant-MO" href="https://zh.wikipedia.org/zh-mo/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="zh-Hant-TW" href="https://zh.wikipedia.org/zh-tw/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">
<link rel="alternate" hreflang="x-default" href="https://zh.wikipedia.org/wiki"/%E6%AD%A3%E5%88%99%E8%A1%A8%E8%BE%BE%E5%BC%8F">"""

# href="" 表示内容是以href=开头的
# () 小括号表示最终要提取出来的内容
# . 任意单个字符
# .+? 非贪婪模式匹配 尽可能少的匹配内容
# .+ 贪婪模式匹配 尽可能多的匹配


regex = r'href="(.+?)"'

urls_list = re.findall(regex,urls)

for url in urls_list:
    print(url)


print("*" * 100)


s1 = "A123heloB2world你好Bxxxxx世界你好"

print(re.findall(r"A.+B", s1))
print(re.findall(r"A.+?B", s1))
```



### 11. 替换对应内容

```python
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
```



### 12. 分割内容

````python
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
````

