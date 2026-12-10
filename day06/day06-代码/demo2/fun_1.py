"""
    函数的注释
"""

def f1(name : str , age : (1,100) , sex : "用户的性别") -> bool:
    """
    用于演示函数注释的函数
    :param name:  用户的姓名
    :param age:  用户的年龄
    :param sex:  用户的性别
    :return: 返回用户是否成年
    """
    print(name)
    print(age)
    print(sex)
    return "abc"


result = f1(12,200,"你好")

print(result)