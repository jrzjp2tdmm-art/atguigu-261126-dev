"""
    读写文件底层使用IO流 流使用完毕 必须要关闭 否则容易造成资源泄露
    读文件 绝对路径的方式

    默认读取文件的编码格式是按照本地平台(操作系统)来设定 我们使用中文操作系统默认的读取的编码格式为GBK

    ANSI 不是固定分编码格式 是跟随操作系统灵活变化的 在中文操作系统中表示 GBK
"""



# open("C:\\Users\\WHD\Desktop\\a.txt")
# file = open("C:/Users/WHD/Desktop/a.txt",encoding="utf-8")
file = open("C:/Users/WHD/Desktop/a.txt") #默认使用GBK

read_data = file.read(1)
print(read_data)

read_data = file.read(1)
print(read_data)

read_data = file.read(1)
print(read_data)

file.close() #关闭文件 关闭流