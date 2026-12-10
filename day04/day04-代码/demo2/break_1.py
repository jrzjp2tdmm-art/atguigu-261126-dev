"""
    break 打破 折断
    作用于循环中 用于结束(中断)循环 未执行完的循环次数 不再执行

    需求：模拟跑步10圈 跑完第6圈 太累了 直接退出 回家
"""


for i in range(1,11):
    print(f"跑步第{i}圈")
    if i == 6:
        print("太累了，退出比赛")
        break
        print("hello world")  # 不可达代码

print("程序结束")