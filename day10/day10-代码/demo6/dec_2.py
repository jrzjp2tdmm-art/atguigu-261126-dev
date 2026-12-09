"""
    类装饰器  编写类作为装饰器使用

    类中必须书写两个函数
    __init__ 用于接收被装饰的函数对象
    __call__ 用于装饰函数
"""

class Logger:
    def __init__(self,func):
        self.func = func

    def __call__(self,*args,**kwargs):
        print(f"{self.func.__name__}函数执行了")
        result = self.func(*args,**kwargs)
        print(f"{self.func.__name__}函数执行完毕")
        return result


@Logger
def add():
    print("执行添加操作")
    return "SUCCESS"


print(add())