"""
    作用范围
    表示 变量 等一些数据的作用 可以在哪些范围使用
    Python中的范围 四种
    L Local 局部作用域
    E Enclosing 嵌套作用域
    G Global 全局作用域
    B Builtins 内建作用域(Python解释器自带 提供好的  )

    当我们访问一个变量 会默认从以上四个范围进行查找 直到找到为止 如果找不到 则报错

"""

# len = "Global 全局作用域的len变量"

def outer():
    # len = "Enclosing 嵌套作用域的len变量"
    def inner():
        # len = "Local 局部作用域的len变量"
        print(len)
    inner() # 在outer()函数内调用inner()函数


outer()