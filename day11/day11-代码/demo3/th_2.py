"""
    创建线程方式2  编写类继承Thread类  重写run方法
"""
import threading as th
import time


class MyThread(th.Thread):
    def __init__(self, name):
        super().__init__()
        self.name = name

    def run(self):
        for i in range(5):
            print(f"线程的名称{th.current_thread().name}打印数据{i}")
            time.sleep(0.5)


if __name__ == '__main__':
    th1 = MyThread("线程A")
    th2 = MyThread("*****线程B*****")

    th1.start()
    th2.start()

    th1.join()
    th2.join()

    print("程序结束")
