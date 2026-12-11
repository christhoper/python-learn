# 别名方式
import random as jhd_rd 
print(jhd_rd.randint(1, 100))

 # 导入某个功能
from random import randint
print(randint(1,100))

# 将某个功能替换成别名
from random import randint as jhd_int
print(jhd_int(1, 100))

import jhd_log
jhd_log.separator()

from jhd_log import warn_msg
warn_msg("测试")

import jhd_contants
print(f"{jhd_contants.NAME} - {jhd_contants.AGE}")

from typing import Self
class Vector:
    def __init__(self, items: list[int]) -> None:
        # 防止实例间共享
        self.items = list(items)

    def __len__(self) -> int:
        return len(self.items)

    def __add__(self, other: Self) -> Self:
        # 判断两数组维度是否一样
        if len(self) != len(other):
            raise "两个数组维度不一样，不能add操作"
        else:
            return Vector([a + b for a, b in zip(self.items, other.items)])


v1, v2 = Vector([1, 2, 3]),  Vector([4, 5, 6])
rs = v1 + v2
print(rs)