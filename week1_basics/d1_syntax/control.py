
# a = int(input("a三角形边长"))
# b = int(input("b三角形边长"))
# c = int(input("c三角形边长"))
# if a + b > c and a + c > b and b + c > a:
#     if a == b and b == c:
#         print("等边三角形")
#     elif a == b or b == c or a == c:
#         print("等腰三角形")
#     else:
#         print("其他三角形")
# else:
#     print("不是三角形")


# # 正确名字和密码，hendy/123456
# correctname = "hendy"
# correctpassword = "123456"
# username = input("请输入正确用户名")
# password = input("请输入正确登录密码")
# while True:
#     if username != correctname:
#         username = input("请输入正确用户名")
#     elif password != correctpassword:
#         password = input("请输入正确登录密码")
#     else:
#         print("登录成功")
#         break

import random
# 猜数字游戏
randomNum = random.randint(1, 100)
while True:
    num = int(input("请输入数字"))
    if num == randomNum:
        print("恭喜你，猜中了")
        break
    elif num > randomNum:
        print("你输入的数字过大")
    else:
        print("你输入的数字过小")



    # 用户输入10个数字，排序好（升序），返回该数组的最大、最小、平均值
num_list = []
for num in range(0, 10, 1):
    num = int(input("输入10数字"))
    num_list.append(num)
    if num_list.count == 10:
        break
num_list.sort()#reverse=True
print(f"{num_list}, {num_list[0]}, {num_list[-1]}, {sum(num_list)/len(num_list)}")