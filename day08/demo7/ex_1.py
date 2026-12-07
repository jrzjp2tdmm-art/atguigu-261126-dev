"""
    assert 断言 用于判定某个条件是否成立 如果成立 则程序继续执行
    如果不成立Python解释器将会自动 创建一个AssertionError对象 并且抛出
"""

def get_sum(num1, num2):
    assert isinstance(num1 , (int , float)) and isinstance(num2 , (int , float)) , "num1或者num2类型错误"
    return num1 + num2


print(get_sum(1, 2))
print(get_sum(1, 2.1))
print(get_sum(1, 2.1))

print("-" * 100)

def add(num1,num2):
    assert isinstance(num1,(int,float)) , "num1类型错误"
    assert isinstance(num2,(int,float)) , "num2类型错误"
    return num1 + num2


print(add(1, 2))
print(add(1, "2.1"))