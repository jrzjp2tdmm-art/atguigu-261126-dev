"""
    嵌套循环的运作流程 以及  打印图案的规律
    外层循环与内层循环：外层循环执行一次 内层循环要执行一轮

    可以使用循环 打印图案 正三角形 平行四边形等等
"""

for j in range(6):  # 行
    for i in range(3): # 列
        print("*",end="")
    print()

print("-" * 50)


for i in range(1,10):
    for j in range(1,i + 1):
        print(f"{i} * {j} = {i * j}" , end= "\t")
    print()

