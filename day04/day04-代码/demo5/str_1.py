"""
    字符串创建和使用
    prefix 前缀
    suffix 后缀
"""
print("-------------------------字符串访问----------------------------------")
s1 = "hello world"
print(s1)
print(s1[0],s1[1],s1[2],s1[3],s1[4],s1[5])
print(s1[-1],s1[-2],s1[-3],s1[-4],s1[-5],s1[-6])
print(s1[1:2])
print(s1[1:-1])
print(s1[1:])
print(s1[0:-2])
print("----------------------------字符串相加  拼接-------------------------------")

s1 = "abc"
s2 = "ABC"
print(s1 + s2)

print("----------------------------字符串乘法-------------------------------")
s1 = "abc"
print(s1 * 2)
print(s1 * 3)

print("----------------------------字符串成员运算符-------------------------------")

s1 = "abc"
print("a" in s1)
print("b" not in s1)

print("----------------------------原始字符串-------------------------------")

s3 = "a\nb\nc"
print(s3)

print(repr(s3))

print(r"a\nb\nc")
print(R"a\nb\nc")

print("----------------------------replace替换字符串-------------------------------")

s4 = "abc abc abc"
print(s4.replace("a", "A"))
print(s4.replace("ab", "A"))
print(s4.replace("abc", "中国hello"))
print(s4.replace("a", "A" , 2))

print("----------------------------split分割字符串-------------------------------")

s5 = "a b c a b c a-b-c"
str_list = s5.split(" ")
print(str_list)

s5 = "a:b:c:a b c a-b-c"
print(s5.split(":"))
print(s5.split("a"))

print("----------------------------join拼接字符串-------------------------------")

l1 = ["www" , "atguigu" ,"com"]

print(".".join(l1))

print("----------------------------removeprefix删除前缀-------------------------------")

s6 = "abchelloworld"
print(s6.removeprefix("a"))
print(s6.removeprefix("ab"))
print(s6.removeprefix("abc"))

print("----------------------------removesuffix删除后缀-------------------------------")

s6 = "abchelloworld"
print(s6.removesuffix("d"))
print(s6.removesuffix("ld"))
print(s6.removesuffix("rld"))

print("----------------------------upper转换为大写-------------------------------")

s6 = "abchelloworld123中文"
print(s6.upper())

print("----------------------------lower转换为小写-------------------------------")


s7 = "ABCHELLOWORLD123中文"
print(s7.lower())

print("----------------------------capitalize将首字母大写 其余小写-------------------------------")

s7 = "ABCHELLOWORLD123中文"
print(s7.capitalize())


print("----------------------------title将每个单词首字母大写 其余小写-------------------------------")

s8 = "hello world"
print(s8.title())


print("----------------------------len获取字符串中字符的数量 -------------------------------")
s9 = "abc def"
print(len(s9))

print("----------------------------max  min  sum 获取最大、最小 字符 -------------------------------")

s10 = "abcABC你好"
print(max(s10))
print(min(s10))
# print(sum(s10)) # TypeError: unsupported operand type(s) for +: 'int' and 'str'

print("----------------------------find查找某个字符串第一次出现的位置 不存在返回-1 -------------------------------")


s4 = "ABCabc abc abc"
print(s4.find("a"))
print(s4.find("ab"))
print(s4.find("abc"))
print(s4.find("x")) # -1 表示未找到 不存在

print("----------------------------index查找某个字符串第一次出现的位置 不存在则报错 -------------------------------")

s4 = "ABCabc abc abc"
print(s4.index("a"))
print(s4.index("ab"))
print(s4.index("abc"))
# print(s4.index("x")) # ValueError: substring not found

print("----------------------------count 查找子串出现的次数 -------------------------------")

s4 = "abc abc abc a"
print(s4.count("a"))
print(s4.count("ab"))
print(s4.count("abc"))

print("----------------------------startswith 判断字符串是否以指定的内容开头  -------------------------------")
s4 = "abc abc abc a"
print(s4.startswith("a"))
print(s4.startswith("ab"))
print(s4.startswith("abc"))
print(s4.startswith("xyz"))

print("----------------------------endswith 判断字符串是否以指定的内容结尾  -------------------------------")

s4 = "abc abc abc a"
print(s4.endswith("a"))
print(s4.endswith("ab"))
print(s4.endswith("abc"))
print(s4.endswith("xyz"))

print("----------------------------center 根据指定的宽度 居中字符串  -------------------------------")

s4 = "abc"
print(s4.center(20,"*"))


print("----------------------------isalnum 检查字符串是否非空且只包含字母(英文字母+汉字)和数字  -------------------------------")

s5 = "abc中文123%&"
print(s5.isalnum())

print("----------------------------isalpha 检查字符串是否非空且只包含字母(英文字母+汉字)  -------------------------------")

s5 = "abc中文123"
print(s5.isalpha())

print("----------------------------isascii 检查字符串是否只包含ASCII码  -------------------------------")
s5 = "abc123中"
print(s5.isascii())

print("----------------------------isdecimal 检查字符串是否只包含十进制数值   -------------------------------")
s6 = "12345²"
print(s6.isdecimal())

s7 = "0X4E2D"
print(s7.isdecimal())



print("----------------------------isdigit 检查字符串是否只包含数值   -------------------------------")
s6 = "12345²³"
print(s6.isdigit())

s7 = "0X4E2D"
print(s7.isdigit())