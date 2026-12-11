"""
    创建线程方式   threading 模块的 Thread类

    我们通过print()函数 内容本身 和 换行符 是分开输出的 所以多个线程情况下
    有可能还未来得及换行 又输出了新的内容

"""

import threading as th
import time

def task():
    for i in range(5):
        print(f"当前线程的名称{th.current_thread().name}线程id{th.current_thread().ident}")
        time.sleep(0.1)


if __name__ == '__main__':
    th1 = th.Thread(target=task)
    th2 = th.Thread(target=task)

    th1.start()
    th2.start()

    th1.join()
    th2.join()

    print("程序结束")




