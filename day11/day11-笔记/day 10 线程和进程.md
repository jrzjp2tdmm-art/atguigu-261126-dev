## day 10 线程和进程

### 1. 进程

> 进行中应用程序 ， 软件或者服务的运行状态。
>
> 属于CPU分配资源的最小单位。比如划分网络、内存、CPU等资源

### 2. 线程

> 线程是包含在进程之中，一个进程至少需要一个线程才可以运行(执行)。
>
> 线程属于CPU调度执行的最小单位。

### 3.  进程、线程的执行机制

> 在单核心CPU场景下，进程以及线程是"随机"轮流交替执行的。并不是真正的随机，只是从我们的角度观察，多次执行顺序是无法保证的。
>
> 因为CPU执行进程或者线程要参考的因素比较多：
>
> 1.CPU时间片轮，CPU执行以毫秒为单位(1秒等于1000毫秒)，每个非常短暂的时间(20ms左右)就切换一次任务。
>
> 2.线程优先级，优先级越高的线程先执行的概率较大(并不能保证一定会优先执行)
>
> 3.实际硬件环境
>
> 因为切换任务的频率非常快，所以在宏观的角度，多个任务是同时执行的。微观的角度，是轮流交替执行的。

### 4. 同步和异步

> 同步：多个线程排队执行(线程安全，效率低)
>
> 异步：各自执行各自的(线程不安全，效率高)

### 5.并发和并行

> 并发：同时发生，轮流交替执行。
>
> 并行：真正意义上的同时执行。

### 6. 进程

#### 6.1 创建进程方式1

```python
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
    process_1 = mp.Process(target=task,name="进程A")
    process_2 = mp.Process(target=task,name="*******进程B*******")


    process_1.start() # 表示进程准备就绪 等待CPU执行
    process_2.start() # 表示进程准备就绪 等待CPU执行


    #join 函数 表示主进程 等待 子进程 运行完毕 然后再结束
    process_1.join()
    process_2.join()

    print("程序结束")
```

#### 6.2 创建进程方式2

````python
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

````

#### 6.3 创建进程方式3

```python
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


    for i in range(3):
        # pool.apply(func=task,args=(i,))  # 同步执行 排队机制
        pool.apply_async(func=task,args=(i,))  # 同步执行 排队机制


    pool.close() # 这里不是关闭进程池 而是不再接收新的任务


    pool.join()  # 表示主进程等待  进程池中的子进程  执行完毕 再结束

    print("程序结束")
```

### 7. 进程之间默认不共享数据

````python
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

````

### 8. 进程之间共享数据

```python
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






```

### 9. 进程之间使用队列共享数据

```python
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




```

```python
"""
    演示队列阻塞和非阻塞的效果
    阻塞：等待  要指定等待时间
    非阻塞：不等待 无需设置等待时间

"""

from multiprocessing import Queue

queue = Queue(3)

queue.put(1,block=False)
queue.put(2,block=False)
queue.put(3,block=False)
# queue.put(4,block=False) #  queue.Full 报错 因为队列已满

# queue.put(4,block=True,timeout=5)

print(queue.get())
print(queue.get())
print(queue.get())
print(queue.get(block=True,timeout=2))  #  _queue.Empty 因为队列为空



print("程序结束")





```

### 10. 线程

#### 10.1 创建线程方式1

```python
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





```

#### 10.2 创建线程方式2

```python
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

```

#### 10.3 创建线程方式3

```python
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


```



### 11. 线程安全问题

```python
"""
    使用锁解决线程安全问题
"""

import threading as th
import time

tickets = 10

lock = th.Lock()

def buy_ticket():
    global tickets
    while True:
        time.sleep(0.5)
        lock.acquire()  # 上锁
        if tickets == 0:
            lock.release() # 解锁
            break
        tickets -= 1
        print(f"用户：{th.current_thread().name}抢到了第{10 - tickets}票，还剩余{tickets}票")
        lock.release() # 释放锁
    print("票售罄了")


if __name__ == '__main__':
    zs = th.Thread(target=buy_ticket, name="赵四")
    xb = th.Thread(target=buy_ticket, name="小宝")
    dn = th.Thread(target=buy_ticket, name="大拿")

    xb.start()
    zs.start()
    dn.start()

    zs.join()
    xb.join()
    dn.join()

    print("程序结束")



```

### 12. GIL

#### 12.1 介绍

> GIL全局解释器锁的存在背景：早期的C语言是不支持多线程的，后续Python使用C语言的代码，为了解决多线程线程安全的问题，加入了GIL，这样就可以保证Python中同时只能有一个线程在执行了。

#### 12.2 Python擅长处理的任务

* IO密集型任务：文件读写，网络请求等 Python擅长处理此类任务 
* CPU密集型任务：图片，视频，音频处理，信号转换(傅里叶信号转换)等等  需要充分利用多线程以及本地硬件环境的支持

> Python擅长处理IO密集型的任务，而影响这类任务性能的瓶颈是：磁盘读写速度，网速，服务响应速度等等。所以Python中即使加入了
>
> GIL（全局解释器锁），对于此类任务是没有影响的。

* 后续我们会学习协程，Python中通过协程来处理并发请求。