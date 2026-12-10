"""
    continue 继续
    作用于循环中 用于结束本次循环 继续开始下一次新的循环

    需求：模拟跑步10圈 跑到第8圈  太累了  休息一圈 再继续

"""

for i in range(1,11):
    if i == 8:
        print("太累了，休息一圈")
        continue
        print("hello world")  # 不可达代码 因为上方的continue会提前结束本次循环 开始新的循环
    print(f"跑步第{i}圈")

print("-------------------------------------------------------")

result = 0

for i in range(1,11):
    if i % 2 != 0:
        continue
    result += i

print(result)

print("-------------------------------------------------------")

result = 0

for i in range(1,11):
    if i % 2 == 0:
        result += i

print(result)





print("程序结束")

