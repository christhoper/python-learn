
# 指定frome ... import * 只能导入哪些功能、变量等
__all__ = ["separator"] # warn_msg frome ... import * 时不能使用warn_msg方法

def separator():
    print("- " * 50)


def warn_msg(text: str):
    print(text)