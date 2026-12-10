"""
    else关键字还可以书写在循环之后 表示循环正常执行完毕 将执行的代码

    如果else结构中的代码没有执行 说明循环提前结束(中断) 即在循环中使用了 break

"""

for i in range(1,11):
    if i == 8:
        print("太累了")
        break
    print(f"跑步第{i}圈")
else:
    print("恭喜你，完成比赛")


print("程序结束")

