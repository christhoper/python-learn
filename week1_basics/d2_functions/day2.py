
# 不定长参数： *args
# 一个星号，表示收集所有参数，装进一个tuple里
def go_school(*args):
    for arg in args:
        print (f"{arg}")

go_school("bike", "car")

# 关键字传递参数：**kwargs
# 两个星号，表示收集所有参数，装进一个dict里
def learn(**kwargs):
    for k, v in kwargs.items():
        print(f"{k}={v}")
s = {"c":"中文", "m":"数学"}
learn(**s)


# lamda 匿名函数
# 定义： lamda 参数列表: 函数体
sum1 = lambda x, y: (x + y)
print(sum1(1, 2))

out_line = lambda : print("无参匿名函数无参匿名函数无参匿名函数无参匿名函数")
out_line()

# 1. 可变默认参数陷阱（Swift 不会遇到，Python 特有）
#    往 bucket 里追加 item 并返回；不传 bucket 时，每次调用都要拿到全新的列表
def append_item(item, bucket: list | None = None) -> list:
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

a = [1]
b = [2]
test = append_item(1, [2, 3])
print(f"{test}")

content = " jhdhdj "
print(f"{content.find('D')},  {content.count('j')}, {content.strip()}, {content.startswith(' ')}")


# 2. *args：任意数量求和，不传返回 0
def total(*nums: float) -> float:
    if nums is None:
        return 0
    return sum(nums)

print(f"{total(1.00, 2, 3)}")

# 3. **kwargs：拼成查询串 "a=1&b=x"，顺序按传入顺序
def to_query(**kwargs) -> str:
    return "&".join(f"{k}={v}" for k, v in kwargs.items())

print(f"{to_query(a = 10, b = 'x', c = 9.0)}")

import functools
import time
from collections.abc import Callable


data_list = ["C++", "C", "A"]
data_list.sort(key=lambda item: (item[0], len(item)))
print(data_list)
