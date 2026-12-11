"""
    进程池  Process Pool
    池的思想：
        数据库连接池 线程池 进程池 ……
        在没有使用进程池的情况下 每次使用进程需要临时创建 使用完毕之后交给GC回收 如果我们需要频繁的使用进程执行任务
        不推荐同上以上的方式 耗费时间 效率低 推荐使用进程池的方式

        进程池会提前按照我们的设定创建好指定数量的进程对象  当我们需要使用的时候从进程池直接获取 避免了临时创建效率低的问题
        当我们使用某个进程处理任务完毕之后 不会销毁 而是归还到池中 这样可以实现进程对象的复用
"""
from multiprocessing import Pool
import os
import time


def task(task_name):
    print(f"进程池执行任务{task_name} , 进程id{os.getpid()}正在执行")
    time.sleep(0.5)
    print(f"进程池执行任务{task_name} , 进程id{os.getpid()}执行完毕")

if __name__ == "__main__":

    pool = Pool(3) # 提前创建好3个进程对象


    for i in range(5):
        # pool.apply(func=task,args=(i,))  # 同步执行 排队机制
        pool.apply_async(func=task,args=(i,))  # 同步执行 排队机制


    pool.close() # 这里不是关闭进程池 而是不再接收新的任务


    pool.join()  # 表示主进程等待  进程池中的子进程  执行完毕 再结束

    print("程序结束")






