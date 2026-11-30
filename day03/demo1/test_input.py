"""
    input()函数 用于接收用户输入的数据 接收到数据都是str类型
"""


name = input("请输入你的名字\n")
print(f"你输入的名字是:{name}，{type(name)}")

age = input("请输入你的年龄\n")
print(f"你输入的年龄是{age},{type(age)},{1 + 2}")

height = input("请输入你的身高\n")
print(f"你输入的身高为{height}，{type(height)}")

# 在实际软件开发工作中  凡是以is开头的内容 表示为布尔类型的数据
is_happy = input("请输入你今天是否开心？True/False\n")
print(f"你输入的是否开心为：{is_happy}，{type(is_happy)}")

print("程序结束")


