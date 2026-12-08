words = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
# for word in words:
#     if len(word) > 5:
#         print(f"{word} has more than 5 letters.")
#     elif len(word) == 5:
#         print(f"{word} has exactly 5 letters.")
#     else:
#         print(f"{word} has less than 5 letters.")

# last_word = words[-2]
# print(f"{last_word}")

words.append("hendy")
words.append("zhang")
# print(f"{words}")

# 替换元素
# 括号里面的数字表示要替换的元素的索引，等号右边的列表表示要替换成的新元素。
# [start:end]表示要替换的元素的范围(左闭右开），start表示起始索引，end表示结束索引（不包括end索引对应的元素）。
# words[1:2] = ['Baba', 'Cherr']
# print(f"{words}")
# words[1:2] = []
# print(f"{words}")
# 清空数组
# words[:] = []
# print(f"{words}")
# print(f"{len(words)}")

news = words[-3:]
print(f"{news}")

# 取最后两个元素
def last_two_words(items: list) -> list:
    if len(items) < 2:
        raise ValueError("List must contain at least two items.")
    return items[-2:]

testList = last_two_words(words)
print(f"{testList}")


# 字典类型
users = {"J": "Hendy", "Z": "Zhang", "A": "Alice"}
# 策略：创建一个副本
# for user, status in users.copy().items():
#     if status == "Hendy":
#         del users[user]
# print(f"{users}")

# 策略: 创建一个新多项集
active_users = {}
for user, status in users.copy().items():
    if status == "Hendy":
        active_users[user] = status
print(f"{active_users}")


# range()函数
# for i in range(5):
#     print(f"{i}")

# # 左闭右开，不包含右开数
# range = list(range(5, 10))
# print(f"{range}")

# 根据步长生成数列 （2,5,1）表示从2开始到5结束，步长为1
range1 = list(range(2, 5, 1))
range2 = list(range(5, 10, 2))
print(f"{range1}")
print(f"{range2}")

# 快速遍历列表并获取索引，Swift/OC也有该函数
for i, word in enumerate(words):
    print(f"Index: {i}, Word: {word}")

# pass语句是一个空操作，什么也不做。它的作用是为了保持程序结构的完整性。
# 等待键盘输入control + c来终止程序
# while True:
#     pass

# match语句是Python 3.10引入的结构化模式匹配语句，它可以用来替代传统的if-elif-else语句。
def http_error(status):
    match status:
        case 400:
            return "Bad request"
        case 404:
            return "Not found"
        case 418:
            return "I'm a teapot"
        # 相当于swift中case 500, 501, 502，匹配多个值
        case 500 | 501 | 502:
            return "Internal server error"
        # 相当于swift中的_，OC中的default
        case _:
            return "Something's wrong with the internet"
http_status = http_error(501)
print(f"{http_status}")

# 元组，swift中叫元组，OC中叫结构体，Python中叫元组
points = (5, 10)
match points:
    case (0, 0):
        print("Origin")
    case (0, y):
        print(f"Y={y}")
    case (x, 0):
        print(f"X={x}")
    case (x, y):
        print(f"X={x}, Y={y}")
    case _:
        print("Not a point")


# class 最通用类，自己写init方法，Swift中叫构造函数，OC中叫初始化方法
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def where_is_point(point):
    match point:
        case Point(x=0, y=0):
            print("Origin")
        case Point(x=0, y=y):
            print(f"Y={y}")
        case Point(x=x, y=0):
            print(f"X={x}")
        case Point(x=x, y=y):
            print(f"X={x}, Y={y}")
        case _:
            print("Not a point")

point1 = Point(3, 0)
where_is_point(point1)
print(f"Point1: X={point1.x}, Y={point1.y}")

# in关键字，确认是否包含某个值
if point1.x in {3}:
    print("包含位置")

# 数据类：最像结构体，不需要手动写init方法，Swift中叫结构体，OC中叫结构体，Python中叫数据类
# 支持默认值，不可变（frozen=True），支持比较（order=True），支持哈希（hash=True）
from dataclasses import dataclass
@dataclass
class User:
    name: str
    age: int

user1 = User(name="Hendy", age=30)
print(f"User1: Name={user1.name}, Age={user1.age}")

# 命名元组，支持默认值，不可变（frozen=True），支持比较（order=True），支持哈希（hash=True）
from typing import NamedTuple
class UserTuple(NamedTuple):
    name: str
    age: int
userTuple = UserTuple(name="Zhang", age=25)
print(f"UserTuple: Name={userTuple.name}, Age={userTuple.age}")    

# 函数定义
# 斐波那契数列
def fib(n):
    a, b = 0, 1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
fib(1000)

# 带默认值参数方法，跟swift差不多
def createOrder(price, type = 2, lots = 0.01) -> float:
    while True:
        print("下单")
        if type == 3: 
            print("Sell")
            break
    return 0.001

price = createOrder(price="1000", type=3)
print(f"{price}")


# 默认值在作用域
i = 5
def f(arg=i):
    print(arg)

i = 19
f()  

# 默认值只计算一次，默认值为数组、字典或类实例等可变对象时，会产出与规则不同结果
def ap(value, defaultL = []):
    defaultL.append(value)
    return defaultL

print(ap(1)) # [1]
print(ap(2)) # [1, 2]
print(ap(3)) # [1, 2, 3]

# # 如何改进：
# def ap(value, defaultL = None):
#     if defaultL is None:
#         defaultL = []
#     defaultL.append(value)
#     return defaultL

# print(ap(1)) # [1]
# print(ap(2)) # [2]
# print(ap(3)) # [3]

# 当**作为最后一个形参时，将接受一个字典
def cheeseshop(kind, *arguments, **keywords):
    print("你们有什么东西", kind)
    for arg in arguments:
        print(arg)

    for kw in keywords:
        print(kw, ":", keywords[kw])

cheeseshop("方便面",
            "康师傅", 
            "老谭牛肉面", 
            shopkeeper = "hendy",
            sheller = "zhang")        

# 函数调用要求独立的位置参数，如果这些参数不是独立的，则必须使用关键字“*”把实参从列表或者元组解包出来。
args = [3, 9, 3]
print(f"{list(range(*args))}") # [3, 6]

# lambda表达式，匿名函数，lambda参数: 表达式
def make_incrementor(n):
    return lambda x: x + n
result = make_incrementor(42)
print(f"{result(0)}")  # 输出: 42
print(f"{result(1)}")  # 输出: 43


def my_function():
    """这是一个示例函数"""
    pass

print(my_function.__doc__)  # 输出: 这是一个示例函数




import copy
# 可变对象：list、dict、set
# 不可变对象：int、float、str、tuple
a = [1, 2, [3, 4]]
b = copy.copy(a) # 这是浅拷贝，但是对于嵌套的可变对象，仍然是引用传递
b[0] = 99
print(f"a: {a}, b: {b}") # a: [1, 2, [3, 4]], b: [99, 2, [3, 4]]
# b修改嵌套的可变对象，a也会受到影响
# b[2].append(5)
# print(f"a: {a}, b: {b}")
# 但是如果是下标直接赋值，则不会影响
b[2] = [6, 7]
print(f"a: {a}, b: {b}") # a: [1, 2, [3, 4]], b: [99, 2, [6, 7]]
# 所以用append、extend、insert等方法修改嵌套的可变对象，a也会受到影响
# 下标直接赋值则不会影响

deep_b = copy.deepcopy(a) # 这是深拷贝，嵌套的可变对象也会被拷贝
deep_b[2].append(5)
print(f"a: {a}, deep_b: {deep_b}") # a: [1, 2, [3, 4]], deep_b: [1, 2, [3, 4, 5]]


# 队列实现用collections.deque，支持从两端添加和删除元素
from collections import deque
# 双端队列，支持从两端添加和删除元素
queue = deque(["apple", "banana", "cherry"])
queue.append("date")  # 从右端添加元素
queue.append("elderberry")  # 从右端添加元素，目前排序应该是 ["apple", "banana", "cherry", "date", "elderberry"]
queue.popleft()  # 从左端删除元素，删除 "apple"
print(f"{queue}")  # 输出: deque(['banana', 'cherry', 'date', 'elderberry'])
queue.appendleft("fig")  # 从左端添加元素
print(f"{queue}")  # 输出: deque(['fig', 'banana', 'cherry', 'date', 'elderberry'])

# 3x4矩阵转置
matrix = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]
transposed = []
for i in range(4):
    transposed.append([row[i] for row in matrix])
print(f"{transposed}")  # 输出: [[1, 4, 7], [2, 5, 8], [3, 6, 9]]

transposed2 = [[row[i] for row in matrix] for i in range(4)]
print(f"{transposed2}")  # 输出: [[1, 4, 7], [2, 5, 8], [3, 6, 9]]

# 实际应用时，使用zip函数可以更简洁地实现矩阵转置
transposed3 = list(zip(*matrix))
print(f"{transposed3}")  # 输出: [(1, 5, 9), (2, 6, 10), (3, 7, 11), (4, 8, 12)]


del words[0]  # 删除第一个元素
print(f"{words}")  # 输出: ['banana', 'cherry', 'date', 'elderberry', 'fig', 'grape', 'hendy', 'zhang']
words.remove("fig")  # 删除指定元素


# 10. 嵌套推导式：展平二维列表
def flatten(matrix: list[list[int]]) -> list[int]:
    return list(zip(*matrix))

test = [[2, 3, 4], [7, 8, 9]]
print(flatten(test))