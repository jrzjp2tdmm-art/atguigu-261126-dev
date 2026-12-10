"""
    相对路径读取文件
"""

file = open("../b.txt",encoding="utf-8")

print(file.read())

file.close()

print("*" * 100)

file = open("./c.txt",encoding="utf-8")

print(file.read())

file.close()

