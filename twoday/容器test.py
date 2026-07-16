# nums = [2,5,3,5,8,2,9]
# # nums.remove(5)
# # print(nums)
# # nums.pop(-1)
# # print(nums)
# # nums_ = nums[1:4]
# # print(nums_)
# # l = []
# # for i in nums:
# #     if i in l:
# #         continue
# #     l.append(i)
# # print( l)
# #
# # s = set(nums)
# # print( s)
#
# # t = (10,20,30,20,10)
# # print(t.count(20))
# # index = t.index(30)
# # print( index)
# # t2 = (40,50)
# # t3 = t + t2
# # print( t3)
# # # t[0] = 100
# # print( t)
# # a,b,c,d= t3
# # print( a,b,c,d)
#
# students = [
# {"name":"小华","score":88},
# {"name":"小宇","score":75},
# {"name":"小琳","score":92}
# ]
#
# for k,v in enumerate(students):
#     print(k,v)
#
# extra = {"class":"一班"}
# extra_ = {**students, **extra}
# print(extra_)
#
# list_a = [1,3,5,7,9,3,1]
# list_b = [2,3,6,7,10]
# set_a = set(list_a)
# set_b = set(list_b)
# print(set_a & set_b)
# print(set_a | set_b)
# print(set_a - set_b)
# print(set_a ^ set_b)
# set_a.add(11)
# set_a.discard(9)
# num_ = {num for num in list_a if num > 5}
# print(num_)

# 班级所有学生
class_info = [
    {"name":"张三","hobby":["篮球","读书"]},
    {"name":"李四","hobby":["画画","篮球"]},
    {"name":"王五","hobby":["游戏","跑步"]}
]
list = []
for i in class_info:
    for j in i["hobby"]:
        list.append(j)
print( list)
set = set(list)
print( set)
if "篮球" not in set:
    print("没有篮球")
else:
    print("有篮球")
s = "bananaappleorange"
dict = {}
for i in s:
    if i not in dict:
        dict[i] = 1
    else:
        dict[i] += 1
print( dict)
l = []
for k,v in dict.items():
    if v == 1:
        l.append(k)
print( l)
