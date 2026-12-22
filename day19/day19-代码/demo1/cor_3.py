"""
    协程并发执行的效果
    举例：任务A开始执行 遇到了阻塞的情况 当前任务A挂起 协程管理对象(事件循环对象)切换其它的任务执行
    任务B开始执行  如果也遇到了阻塞的情况 重复上边的操作

    creat_task()函数 将协程函数注册为可被事件循环管理的对象
    gather() 等待所有的协程函数执行完毕以后获取最终的结果

"""
import asyncio
import time


async def task(task_name,delay):
    print(f"{task_name}开始执行")
    await asyncio.sleep(delay)
    print(f"{task_name}执行完毕")
    return f"{task_name}的返回值"

async def main():
    # 将任务A 封装为task 任务对象 并将其加入到EventLoop队列中 如果队列中没有任务 则立即开始执行
    # 子协程让任务
    task_1 = asyncio.create_task(task("任务A" , 1))

    # 将任务B 封装为task 将等待上方的任务A执行完毕 或者遇到阻塞 则执行任务B
    # # 子协程让任务
    task_2 = asyncio.create_task(task("任务B" , 2))

    result_list = await asyncio.gather(task_1,task_2) # 获取这两个任务的返回值

    print(result_list)

if __name__ == '__main__':

    begin = time.time()

    asyncio.run(main()) # 主协程任务

    end = time.time()

    print(end - begin)



