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
print(queue.get())
# print(queue.get(block=True,timeout=2))



print("程序结束")




