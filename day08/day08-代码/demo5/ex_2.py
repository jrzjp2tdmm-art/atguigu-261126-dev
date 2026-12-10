"""
    使用finally关闭IO流资源
    书写在finally中的关闭资源操作 除了可以保证顺利的关闭之外 可以提高代码的可读性
"""


try:
    writer = open("a.txt","wt")

    writer.write("世界你好 hello world 6666")

    print(10 / 0)
except ValueError as e:
    print(e)
finally:
    print("执行finally中的关闭操作")
    writer.close()


