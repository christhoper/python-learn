
# 空对象
class Person:
    name: str
    age: int
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

per = Person(name="John", age=10)
per.name = "jhd"
per.age = 30
print(per.__dict__)


class Student:
    pass
s = Student()
# 动态添加属性
s.color = "red"
s.name = "hendy"
print(s.__dict__)

from dataclasses import dataclass
# 禁止动态添加字段，使用__dict__等
# @dataclass(slots=True)
class Car:
    color: str
    def __init__(self, color: str):
        self.color = color

    # 定义时是方法，使用时是属性
    # 原理：把函数装进一个property对象，然后把这个对象赋值给类属性
    @property
    def price(self):
        return self._price

    # 必须先 @property
    # getter / setter 不能直接返回/赋值self.自己，不像swift
    @price.getter
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, price: float):
        self._price = price

    # 添加实例方法: def 方法名(self, 参数名)
    def drive(self, speed: float):
        if speed > 120:
            print("超速了：{}".format(speed))
        else:
            print("当前时速：{}".format(speed))

    def categorys(self, category: list[str]):
        print(category)



car = Car(color = "")
car.color = "red"
car.price = 1000_000
car.drive(120)
# car.price = 100
print(car.price)