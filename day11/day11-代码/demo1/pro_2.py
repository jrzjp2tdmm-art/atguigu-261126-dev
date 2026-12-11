"""
    创建多进程方式2 编写类继承Process类

    调用run函数和start函数的区别？
        调用run函数不会创建新的进程
        调用过start函数会创建新的进程
"""

import multiprocessing as mp

import time


class MyProcess(mp.Process):
    def __init__(self, name):
        super().__init__()  # 因为父类中的__init__初始化了很多默认的数据 如果不调用 则覆盖了父类中__init__
        self.name = name

    def run(self):
        for i in range(5):
            print(f"进程的名称{mp.current_process().name},进程id{mp.current_process().pid}")
            time.sleep(1)


if __name__ == '__main__':
    pro_1 = MyProcess("进程A")
    pro_2 = MyProcess("*****进程B*****")


    pro_1.start()
    pro_2.start()

    pro_1.join()
    pro_2.join()


    print("程序结束")
