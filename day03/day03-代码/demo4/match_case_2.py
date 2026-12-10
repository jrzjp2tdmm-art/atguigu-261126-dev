"""
    根据用户输入的月份 打印当前月份对应的天数
"""

month = int(input("请输入一个月份\n"))

match month:
    case 1 | 3 | 5 |  7 | 8 | 10 | 12:
        print("31天")
    case 4 | 6 | 9 | 11:
        print("30天")
    case 2:
        print("28天")
    case _:
        print("月份输入有误")

print("程序结束")
