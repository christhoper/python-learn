"""D3 · 面向对象

跑测试：make d3
重点：dataclass 替代手写样板、@property（≈ Swift 计算属性）、dunder 让对象像内置类型。
"""

from dataclasses import dataclass


# 1. dataclass + __post_init__ 校验：x、y 都必须 >= 0，否则 raise ValueError
@dataclass
class Point:
    x: int
    y: int

    def __post_init__(self) -> None:
        if self.x >= 0 and self.y >= 100:
            pass
        else:
            raise "x、y 都必须 >= 0"


# 2. frozen + order：不可变、可比较大小、可作字典 key（这里不用写实现，理解即可）
#    测试会检查 Money(1) < Money(2) 以及能作为 dict 的 key
@dataclass(frozen=True, order=True)
class Money:
    amount: int
    currency: str = "CNY"


# 3. @property：area 只读计算属性；width / height 赋值时校验 > 0
class Rectangle:
    def __init__(self, width: int, height: int) -> None:
        # if width > 0 and height > 0:
        self.width = width
        self.height = height
        # else :
        #     raise "宽和高必须大于0"

    @property
    def width(self) -> int:
        return self._width
        raise NotImplementedError

    @width.setter
    def width(self, value: int) -> None:
        self._width = value
        # raise NotImplementedError

    @property
    def height(self) -> int:
        return self._height
        raise NotImplementedError

    @height.setter
    def height(self, value: int) -> None:
        self._height = value
        raise NotImplementedError

    @property
    def area(self) -> int:
        return self._width * self._height
        raise NotImplementedError


# 4. dunder：实现 __add__（逐元素相加）、__eq__、__repr__、__len__
#    repr(Vector([1, 2])) == "Vector([1, 2])"
class Vector:
    def __init__(self, items: list[int]) -> None:
        raise NotImplementedError

    def __add__(self, other: "Vector") -> "Vector":
        raise NotImplementedError

    def __eq__(self, other: object) -> bool:
        raise NotImplementedError

    def __repr__(self) -> str:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    # 5. classmethod 工厂：Vector.from_string("1,2,3") -> Vector([1, 2, 3])
    @classmethod
    def from_string(cls, text: str) -> "Vector":
        raise NotImplementedError

    # 6. __call__：让实例可以像函数一样调用，返回长度
    def __call__(self) -> int:
        raise NotImplementedError

