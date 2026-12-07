"""
    with关键字属于语法糖 用于简化我们关闭资源的比较啰嗦的样板代码
"""

# writer = open("a.txt","wt")
#
# writer.close()

with open("a.txt","wt") as writer:
    writer.write("hello1")
    writer.write("hello2")
    writer.write("hello3")
    writer.write("hello4")