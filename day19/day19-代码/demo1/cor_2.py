"""
    协程函数串行执行的效果
"""
import asyncio
import time


async def task(task_name,delay):
    print(f"{task_name}开始执行了")
    await asyncio.sleep(delay)
    print(f"{task_name}执行完毕了")


async def main():
    await task("任务A" , 1) # 将其进行注册为任务 加入事件循环队列
    await task("任务B" , 2) # 将其进行注册为任务 加入事件循环队列


if __name__ == "__main__":

    begin = time.time()

    asyncio.run(main())

    end = time.time()

    print(end - begin)