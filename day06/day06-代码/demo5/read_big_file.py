"""
    读取大文件的优化
    对于一些较大的文件 不应该一次性全部读取 有可能超出内存大小
    我们应该多次少量的读取 直到读取完毕
"""

def copy_file(src_file,dest_file):
    reader = open(src_file,"rb")
    writer = open(dest_file,"wb")

    # read(1024) 表示每次读取1024个字节  byte
    while content := reader.read(1024):
        writer.write(content)


copy_file("C:\\Users\\WHD\\Desktop\\抓鱼.jpg","./fish.jpg")