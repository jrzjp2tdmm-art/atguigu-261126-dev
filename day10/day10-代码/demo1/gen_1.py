"""
    生成器send()函数

    send()用于唤醒生成器(继续执行，执行下一次应该停止的位置  yield) 并且向生成器发送数据


    next()和send()的区别？
        next()只用于唤醒生成器
        send()也可以唤醒生成器 可以发送数据给生成器

    使用send()注意事项：
        1.在没有启动生成器之前不能直接send()非None数据  会报错
        TypeError: can't send non-None value to a just-started generator

        2.可以直接send(None) 表示启动生成器 等价于 next(生成器对象)
"""

def f1():
    print("函数中的第1条语句")
    yield 1
    print("函数中的第2条语句")
    yield 2
    print("函数中的第3条语句")
    yield 3

gen_1  = f1()
print(next(gen_1))
print(next(gen_1))
print(next(gen_1))


print("-" * 100)

def f2():
    print("函数中的第1条语句")
    get_value1 = yield 1
    print("通过send函数第一次发送的数据，get_value1的取值为" , get_value1)
    get_value2 = yield 2
    print("通过send函数第二次发送的数据，get_value2的取值为", get_value2)
    yield 3

gen_2 = f2()

# print(next(gen_2))
# print(gen_2.send(100))
# print(gen_2.send(200))

print(gen_2.send(None))
print(gen_2.send(100))
print(gen_2.send(200))






















