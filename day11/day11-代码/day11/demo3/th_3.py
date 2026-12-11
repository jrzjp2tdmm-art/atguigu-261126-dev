"""
    创建线程方式3  线程池
    回顾池的思想：避免重复的创建和销毁 提高重用性
"""
from concurrent.futures import ThreadPoolExecutor
import threading as th
import time

def task():
    print(f"线程名称{th.current_thread().name}开始执行")
    time.sleep(0.5)
    print(f"线程名称{th.current_thread().name}执行完毕")



if __name__ == "__main__":
    # pool = ThreadPoolExecutor(max_workers=2)

    with ThreadPoolExecutor(max_workers=2) as pool:

        for i in range(5):
            pool.submit(task)

    # pool.shutdown() # 不再接收新的任务

    print("程序结束")

