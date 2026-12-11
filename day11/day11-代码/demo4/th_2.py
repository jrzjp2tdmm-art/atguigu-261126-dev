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


