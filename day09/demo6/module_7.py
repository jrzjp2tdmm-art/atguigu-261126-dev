"""
    每个模块都有一个__name__属性 在当前本(自己)模块中访问的时候 __name__属性的值为__main__
    在其他模块访问 __name__为被访问模块的模块名
"""

import module_7


if __name__ == '__main__':

    print(__name__)
    # print(module_7.__name__) #不推荐这样访问
    print("模块7中的输出语句")

    def f2():
        print("模块7中的f2函数")

    f2()