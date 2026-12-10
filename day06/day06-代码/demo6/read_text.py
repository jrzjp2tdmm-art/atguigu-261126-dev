"""
    读取文本文件 可以按照行读取
"""


file = open("../b.txt",encoding="utf-8")

# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")
# print(file.readline(),end="")


print(file.readlines())  #读取所有行 存放到列表中
# ['hello world 世界你好 6666 1\n', 'hello world 世界你好 6666 2\n',
# 'hello world 世界你好 6666 3\n', 'hello world 世界你好 6666 4\n',
# 'hello world 世界你好 6666 5\n',
# 'hello world 世界你好 6666 6\n', 'hello world 世界你好 6666 7']

