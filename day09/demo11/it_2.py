"""
    自定义迭代器
"""
from collections.abc import Iterable, Iterator


class MyIterator:
    def __init__(self, data):
        self.data = data # 用于接收用户传入的待遍历的数据
        self.index = 0 # 初始化下标为0 表示从第一个元素开始遍历

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            cur_item = self.data[self.index]
            self.index += 1
            return cur_item
        raise StopIteration


if __name__ == '__main__':
    l1 = [1,3,5,7,9]

    it1 = MyIterator(l1)

    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1))
    # print(next(it1)) # StopIteration


    print("判断是否属于迭代器：" , isinstance(it1,Iterator))
    print("判断是否属于可迭代对象：" , isinstance(it1,Iterable))

    for i in it1:
        print(i)









