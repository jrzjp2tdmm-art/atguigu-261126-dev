"""
    Python提供了一个Manager类 可以用于进程之间共享数据
    Manager底层属于一个IO通道 负责进程之间传递数据 进而实现共享
"""

import multiprocessing as mp
import time


def build_list(test_list):
    for i in range(10):
        test_list.append(i)
        print(f"进程名称{mp.current_process().name}添加数据",test_list)
        time.sleep(0.1)

if __name__ == '__main__':
    # manager = mp.Manager() #创建Manager对象

    with mp.Manager() as manager:
        list1 = manager.list() # 创建一个交给Manager管理的list
        p1 = mp.Process(target=build_list,name="进程A",args=(list1,))
        p2 = mp.Process(target=build_list,name="*****进程B*****",args=(list1,))
        p1.start()
        p2.start()
        p1.join()
        p2.join()

    # manager.shutdown() #关闭资源Manager对象


    print("程序结束")





