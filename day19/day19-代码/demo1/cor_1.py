"""
    协程函数 协程函数通过async关键字定义 加载def关键字之前
    只有在携程函数内 才可以使用await关键字 表示当前协程函数遇到了一个需要等待的操作
    必须IO请求 网络请求等等
    调用协程函数并不会直接执行 而是会得到一个协程对象  协程需要交给协程管理对象 事件循环对象统一管理
    EventLoop
"""
import asyncio

async def task():
    print("协程任务开始执行")
    await asyncio.sleep(1) # 休眠1秒钟
    print("协程任务执行完毕")



cor_obj = task()

print(cor_obj,type(cor_obj))  # <coroutine object task at 0x000001DA407C68C0> <class 'coroutine'>


asyncio.run(cor_obj) # 交给事件循环对象来执行 EventLoop




