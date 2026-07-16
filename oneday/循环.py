# 打印1~5
# i = 1
# while i <= 5:
#     print(i)
#     i += 1
# else:
#     # 没有被break打断，循环完整走完才执行
#     print("while循环正常结束")


# j = 1
# while j <= 5:
#     print("a",j)
#     j += 1
#     if j == 3:
#         break
    

# for j in range(1,6):
#     print("b",j)
# print("============================")
# for j in range(6):
#     print("c",j)
# print("============================")
# for j in range(1,10,2):
#     print("d",j)

i = 0;
num = 0;
while i <10:
    i += 1
    num += i
print(num)


for i in range(1,21):
    if i % 3 == 0:
        print(i)
    