"""
    读写二进制文件
"""
reader = open("C:\\Users\\WHD\\Desktop\\抓鱼.jpg","rb")

read_data = reader.read()

print(read_data)

writer = open("./copy.jpg","wb")

writer.write(read_data)

reader.close()
writer.close()


