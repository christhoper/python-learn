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