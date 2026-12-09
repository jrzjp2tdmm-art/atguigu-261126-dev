"""
    通过闭包实现 根据用户传入的员工编号计算年终奖
    按照薪酬保密制度 每个人只需要传入员工编号  和 年限   即可 计算年终奖

    计算规则：按照入职年限计算 入职一年 年终奖一个月薪资  入职两年   年终奖两个月薪资
"""

emp_dict = {"1001" : 10000 , "1002" : 20000 , "1003" : 30000 }

def outer_bonus(join_years):
    base = 5000
    def inner_bonus(emp_id):
        return join_years * emp_dict[emp_id] + base
    return inner_bonus


get_inner_bonus = outer_bonus(3)

print(get_inner_bonus("1001"))
print(get_inner_bonus("1002"))
print(get_inner_bonus("1003"))

print("-" * 100)

# 内层函数引用外层函数的变量地址值 引用
print(get_inner_bonus.__closure__) #对象元组 元组类型里边存的是对象 对象是cell类型

# co - code
# freevars  free  variables : 内层函数引用外层函数的自由变量
print(get_inner_bonus.__code__.co_freevars) # 获取到 内层函数引用外层函数的变量名称 字符串元素

print(get_inner_bonus.__closure__[0]) #获取带一个被引用变量的地址值 对象引用
print(get_inner_bonus.__closure__[0].cell_contents) # 将其对应的值获取到

print(get_inner_bonus.__closure__[1]) #获取带一个被引用变量的地址值 对象引用
print(get_inner_bonus.__closure__[1].cell_contents) # 将其对应的值获取到






