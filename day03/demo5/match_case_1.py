"""
    在case'后边书写多个值 之间使用逗号分割
"""

n = (1,2,3)

match n :
    case 1 , 2 , 3:
        print("条件成立")

x = (1,2)
y = (1,3)
match x :  # y 能匹配
    case 1 , 2 | 3 :
        print("成立")


print("程序结束")

