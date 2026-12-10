"""
    遍历元组 方式和遍历列表一致
    三种
"""

t1 = (1,2,3,4,5)
for item in t1:
    print(item)

for i in range(len(t1)):
    print(i,t1[i],sep="元素的值为：")

for index,item in enumerate(t1):
    print(index,item)