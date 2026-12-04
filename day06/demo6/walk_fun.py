"""
    walk()函数 用于遍历文件 可以获取当前所在位置 文件夹名称 以及子文件的名称
"""
import os


for root,dir_name,file_name in os.walk("C://Users//WHD//Desktop"):
    print("当前位置",root)
    print("文件夹名称",dir_name)
    print("文件名称",file_name)

