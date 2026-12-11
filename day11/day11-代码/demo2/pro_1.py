"""
    多个进程之间默认是无法共享数据的
"""

import multiprocessing as mp
import time


def build_list(test_list):
    for i in range(10):
        test_list.append(i)
        print(f"进程名称{mp.current_process().name}添加了数据",test_list)
        time.sleep(0.1)


if __name__ == '__main__':

    list1 = []

    pro_1 = mp.Process(target=build_list,name="进程A",args=(list1,))
    pro_2 = mp.Process(target=build_list,name="******进程B******",args=(list1,))

    pro_1.start()
    pro_2.start()

    pro_1.join()
    pro_2.join()

    print("程序结束")
