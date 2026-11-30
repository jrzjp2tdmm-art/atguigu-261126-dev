"""
    如果使用match-case处理

    需求：根据学生的名次进行奖励
    第一名 奖励欧洲1日游
    第二名 奖励笔记本一本
    第三名 奖励苹果4袋
    第四名 口头表扬一次
"""

num = input("请输入你的名次\n")

match num:
    case "2":
        print("奖励笔记本一本 ")
    case "1":
        print("奖励欧洲1日游")
    case "4":
        print("口头表扬一次 ")
    case "3":
        print("奖励苹果4袋")
    case _:
        print("继续加油！")

print("程序结束")