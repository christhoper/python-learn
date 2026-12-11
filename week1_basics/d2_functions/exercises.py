"""D2 · 函数与高阶特性

跑测试：make d2
重点：Python 的默认参数、可变参数、闭包、装饰器（≈ Swift 的 property wrapper）。
"""

from collections.abc import Callable


# 1. 可变默认参数陷阱（Swift 不会遇到，Python 特有）
#    往 bucket 里追加 item 并返回；不传 bucket 时，每次调用都要拿到全新的列表
def append_item(item, bucket: list | None = None) -> list:
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


# 2. *args：任意数量求和，不传返回 0
def total(*nums: float) -> float:
    if nums is None:
        return 0
    return sum(nums)

print(f"{total(1.00, 2, 3)}")


# 3. **kwargs：拼成查询串 "a=1&b=x"，顺序按传入顺序
# 两个星号，表示收集所有参数，装进一个dict里
def to_query(**kwargs) -> str:
    return "&".join(f"{k}={v}" for k, v in kwargs.items())


# 4. 关键字专用参数（* 之后的参数只能按名字传）
#    create_user("hendy", 30) 应该抛 TypeError
def create_user(name: str, *, age: int, email: str | None = None) -> dict:
    return {"name": name, "age": age, "email": email}


# 5. 闭包：返回一个计数器，每次调用返回递增的数字，多个计数器互不干扰
def make_counter() -> Callable[[], int]:
    count = 0
    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter

c1 = make_counter()
print(c1())
print(c1())
print(c1())

import functools
import time
# 6. 装饰器：打印被装饰函数的耗时，并且必须保留原函数的 __name__（提示：functools.wraps）
def timer(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args, **kwarges):
        start = time.perf_counter()
        try:
            return func(*args, **kwarges)
        finally:
            print(f"{func.__name__} 耗时 {time.perf_counter() - start:.4f} 秒")
    return wrapper

@timer
def work(n: int) -> int:
    time.sleep(0.12)
    return n * 2

print(work(21))


# 7. 带参数的装饰器：把函数重复执行 n 次，返回最后一次的结果
def repeat(n: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(5)
def say(msg: str) -> str:
    print("执行", msg)
    return msg.upper()

say("你好！")


# 8. 排序：按分数降序，分数相同按名字升序
#    sort_by_score([("a", 10), ("b", 30), ("c", 20)]) -> [("b", 30), ("c", 20), ("a", 10)]
def sort_by_score(rows: list[tuple[str, int]]) -> list[tuple[str, int]]:
    return sorted(rows, key=lambda r: (-r[1], r[0]))

scores = sort_by_score([("a", 10), ("b", 30), ("a", 30), ("c", 20)])
print(scores)
