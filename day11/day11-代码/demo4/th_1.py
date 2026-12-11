"""
    线程安全问题：多个线程共同访问同一个数据 导致的属于不一致的问题

    需求：多线程模拟多人抢票 三个人(线程) 抢10张票
"""
import threading as th
import time

tickets = 10 # 总票数

def buy_ticket():
    global tickets
    while tickets > 0:
        time.sleep(0.5)
        tickets -= 1
        print(f"用户：{th.current_thread().name}抢到了第{10 - tickets}票，还剩余{tickets}票")
    print("票售罄了")


if __name__ == "__main__":

    zs = th.Thread(target=buy_ticket,name="赵四")
    xb = th.Thread(target=buy_ticket,name="小宝")
    dn = th.Thread(target=buy_ticket,name="大拿")

    xb.start()
    zs.start()
    dn.start()

    zs.join()
    xb.join()
    dn.join()

    print("程序结束")

