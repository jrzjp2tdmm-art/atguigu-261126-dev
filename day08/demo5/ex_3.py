"""
    try-finally 不对异常做处理
"""

try:
    writer = open("a.txt","wt")

    writer.write("世界你好 hello world 6666")
    print(10 / 0)
finally:
    print("执行finally中的关闭操作")
    writer.close()
