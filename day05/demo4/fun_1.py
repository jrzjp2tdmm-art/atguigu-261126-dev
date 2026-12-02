"""
    解包传参
"""

def fun_1(a,b,c):
    print(a,b,c)

fun_1(1,2,3)
fun_1(a = 1, b = 2, c = 3)

l1 = [1,2,3]
fun_1(l1[0],l1[1],l1[2])

fun_1(*l1)

t1 = (1,2,3)
fun_1(*t1)

set1 = {1,2,3}
fun_1(*set1)  #不推荐使用集合解包传参 因为位置不固定

set1 = {"hello" , "world" , "abc"}
fun_1(*set1) #不推荐使用集合解包传参 因为位置不固定

d1 = { "b" :True , "c" : 2.5,"a" : 100 ,}
fun_1(*d1)
fun_1(**d1)


fun_1(*"123")


