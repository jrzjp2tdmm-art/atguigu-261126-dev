"""
    关于模块的搜索顺序问题

    1.先从内置的模块中查找(被编译到Python.exe文件中的模块)
    2.当前目录中查找(当前模块所在的目录)
    3.PYTHONPATH环境变量
    4.标准库(安装Python解释器自带的一些库 但是并未被编译到Python.exe文件中)
    5.第三方库 (其他的公司、组织、结构编写的库 我们通过网络下载到本地项目中对应的.venv文件夹内)

    我们可以通过sys.path 查看模块的查找顺序
"""

import time
import sys

print("程序开始执行")

sys_list = sys.path

print(sys_list)

print("---------------------------------------------------------------")

sys_list.append("C://Users//WHD//Desktop") # 不推荐

print(sys_list)

print("---------------------------------------------------------------")

sys_list.insert(0, "C://Users//WHD//Desktop//资料") #  不推荐

print(sys_list)



# time.sleep(1) #休眠1秒钟

print("程序执行完毕")
