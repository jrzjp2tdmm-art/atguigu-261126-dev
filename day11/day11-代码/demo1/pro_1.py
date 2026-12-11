"""
    创建进程方式1  通过Process类创建
"""
import multiprocessing as mp
import time


def task():
    for i in range(5):
        print(f"当前进程名为{mp.current_process().name}，进程id为{mp.current_process().pid}")
        # time.sleep(0.1) # 0.5秒 500毫秒



if __name__ == '__main__':
    process_1 = mp.Process(target=task)
    process_2 = mp.Process(target=task)


    process_1.start() # 表示进程准备就绪 等待CPU执行
    process_2.start() # 表示进程准备就绪 等待CPU执行


    #join 函数 表示主进程 等待 子进程 运行完毕 然后再结束
    process_1.join()
    process_2.join()

    print("程序结束")