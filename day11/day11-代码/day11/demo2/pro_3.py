"""
    继续使用Manager类 使用此类创建队列对象 实现数据的共享
    Queue FIFO First In First Out
    A进程往队列中存放数据 B进程从队列中取数据
"""

import multiprocessing as mp
import random

def put_data(queue):
    for i in range(5):
        num = random.randint(1,5)
        queue.put(num)
        print(f"向队列中存放数据{num}")

def get_data(queue):
    for i in range(5):
        num = queue.get()
        print(num * "*")
        print(f"从队列中取出数据{num}")

if __name__=="__main__":

    manager = mp.Manager()  #使用with优化 无需手动shutdown()
    q1 = manager.Queue()

    pool = mp.Pool(2)

    pool.apply_async(func=put_data,args=(q1,))
    pool.apply_async(func=get_data,args=(q1,))

    pool.close()  # 不再接收新的任务
    pool.join()

    print("程序结束")



