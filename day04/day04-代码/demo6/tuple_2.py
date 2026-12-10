"""
    回顾字符串不可变
"""
s1 = "abc"
s1 = s1 + "def"
print(s1)

t1 = (1,2,3)
t1 = t1 + (4,5,6)
print(t1)

t2 = (1,2,3,[22,33,44])
t2[3].append(55)
print(t2)



