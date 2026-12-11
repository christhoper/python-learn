"""D1 · 语法与数据结构

跑测试：make d1
全部题目都围绕「Swift 里你会、但 Python 写法不一样」的点。
卡住时直接开 REPL 敲一遍：python3.11

注意：本文件里的 raise NotImplementedError 是占位，你替换成实现即可。
"""

# 导入模块，使用模块代码（同包内要用全路径导入，直接 import day1 会找不到）
# from week1_basics.d1_syntax import day1
# day1.ap(1)  # [1]

# 1. 切片：返回最后两个元素（Python 支持负索引，别用下标算长度）
#    last_two([1, 2, 3, 4]) -> [3, 4]
def last_two(items: list) -> list:
    if len(items) < 2:
      raise ValueError("元素数量不够")
    return  items[-2:]


# 2. 一行翻转字符串（切片第三参数是步长）
def reverse_text(s: str) -> str:
    if s is None:
        return ""
    # 第一种,
    # 第一个冒号start表示从第一个元素开始，第二个冒号end表示到最后一个元素结束，第三个冒号step表示步长为-1，即反向取值。
    #return s[::-1]

    # 第二种，先分割成列表，然后反转列表，再拼接成字符串
    return "".join(reversed(s))
    # split()方法将字符串s按照空格分割成一个列表，返回一个新的列表。然后使用reversed()函数对列表进行反转，返回一个迭代器。最后使用join()方法将反转后的列表拼接成一个新的字符串，并返回该字符串。
    texts = s.split()
    return "".join(texts)


# 3. 列表推导式：保留偶数并平方
#    even_squares([1, 2, 3, 4]) -> [4, 16]
def even_squares(nums: list[int]) -> list[int]:
    if nums is None:
        return []
    
    result = []
    for num in nums:
        if num % 2 == 0:
            result.append(num ** 2)
    return result


# 4. 字典推导式：[(name, score)] -> {name: "pass"/"fail"}，60 分及以上 pass
def to_grades(pairs: list[tuple[str, int]]) -> dict[str, str]:
    dic = {name: "pass" if score >= 60 else "fail" for name, score in pairs}
    return dic

# testList = [("Hendy", 50)]
# testDic = to_grades(testList)
# print(testDic)


# 5. enumerate：返回 ["1. apple", "2. banana"]，序号从 1 开始
def numbered(items: list[str]) -> list[str]:
    result = []
    for index, value in enumerate(items, start=1):
        result.append(f"{index}.{value}")
    return result

fruites = ["apple", "banana"]
print(numbered(fruites))


# 6. zip：把两个列表配成字典；长度不一致时以短的为准
def zip_to_dict(keys: list[str], values: list) -> dict:
    result = {}
    for key, value in zip(keys, values):
        result[key] = value
    return result

    # 推导式
    # return {k: v for k, v in zip(keys, values)}




from collections import Counter
# 7. set：返回两个列表的交集，结果按升序排好返回 list
def common(a: list, b: list) -> list:
    res = []
    c1 = Counter(a)
    c2 = Counter(b)
    for value, count in c1.items():
        if value in c2:
            res += [value] * min(count, c2[value])
    res.sort()
    return res
    # set取交集，但是会过滤掉重复元素
    # res = list(set(a) & set(b))
    # return res

random1 = [1, 2, 2, 7, 4, 6, 5]
random2 = [7, 6, 2, 2]
print(common(random1, random2))


# 8. 多返回值：返回 (最小值, 最大值)，一次 return 两个值（本质是 tuple 解包）
def min_max(nums: list[int]) -> tuple[int, int]:
    if not nums:
        raise "数组不能为空或者null"
    # tmp = nums.copy()
    # tmp.sort()
    # return (tmp[0], tmp[-1])
    return min(nums), max(nums)

max_min = [1, 8, 5, 9, 0]
print(min_max(max_min))


# 9. f-string：format_score("hendy", 90) -> "hendy: 90.0 (A)"
#    规则：>=90 A，>=80 B，>=60 C，其余 D。分数保留 1 位小数
def format_score(name: str, score: int) -> str:
    # py3.10才有
    # match(score):
    #     case s if s >= 90:
    #         return f"{name}: {s:.1f} (A)"
    #     case s if s >= 80:
    #         return f"{name}: {s:.1f} (B)"
    #     case s if s >= 60:
    #         return f"{name}: {s:.1f} (C)"
    #     case _:
    #         return f"{name}: {s:.1f} (D)"

    # 传统写法
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "D"
    return f"{name}: {score: .1f} ({grade})"

print(format_score("hendy", 99))


# 10. 嵌套推导式：展平二维列表
def flatten(matrix: list[list[int]]) -> list[int]:
    return list(zip(*matrix))


# 11. 词频统计：只统计字母数字单词，忽略大小写
#     count_words("Hello, hello world!!") -> {"hello": 2, "world": 1}
def count_words(text: str) -> dict[str, int]:
    result: dict[str, int] = {}
    world1 = ""
    for char in text.lower() + " ":
        if char.isalnum():
            world1 += char
        elif world1:
            result[world1] = result.get(world1, 0) + 1
            world1 = ""
    return result
num_count = count_words('Hello, hello world! r r')
print(f"{num_count}")


# 内置函数dir，用于查找模块定义的名称，返回的结果是排序号的
import sys, collections
print(dir(sys))