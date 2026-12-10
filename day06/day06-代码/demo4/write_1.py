"""
    write() 写入文件
    相对路径写入
"""

file = open("./d.txt","a") # w 覆盖写入 a 追加写入

file.write("hello world 世界你好 6666 1\n")
file.write("hello world 世界你好 6666 2\n")
file.write("hello world 世界你好 6666 3\n")

file.close()
