
# 字符串属于可迭代对象


for i in "abc":
    print(i)

l1 = list("abc")
print(l1)


l2 = list((1,2,3,4))
print(l2)


l3 = list({1,2,3,4})
print(l3)

d6 = {x : x**2 for x in range(5)}
print(d6)
