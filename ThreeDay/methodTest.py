# 基础题（列表推导）
# 使用列表推导生成 1～15 所有数字组成的列表
SET = set(data)
range_ = [num for num in range(1, 16)]
# 生成 1～10 每个数乘以 3 的结果列表
in_range_ = [num * 3 for num in range(1, 11)]
# 给定字符串 s = "hello"，用推导取出每个字符形成列表
s = "hello"
s_ = [char for char in s]
# 带 if 过滤
# 1～25 只保留奇数
num_ = [num for num in range(1, 26) if num % 2 != 0]
# 列表 nums = [4,-2,9,-7,13,-1]，只保留正数
nums = [4,-2,9,-7,13,-1]
if_num_ = [num for num in nums if num > 0]
# 取出 1～30 中能被 4 整除的数字
range_if_num_  = [num for num in range(1, 31) if num % 4 == 0]
# 三元 if-else 推导
# 遍历 1~8，大于 5 标记 "大"，否则标记 "小"，生成标签列表
if_num_ = [ "大" if num > 5 else "小" for num in range(1, 9)]
# arr = [2,11,5,19,8]，>=10 保留原值，小于 10 写 0
arr = [2,11,5,19,8]
arr_ = [num if num >= 10 else 0 for num in arr]
# 双层循环推导
# x 取 [1,2]，y 取 [100,200]，生成全部 (x,y) 配对元组列表
x = [1,2]
y = [100,200]
res = [(x,y) for x in x for y in y]
# 二维数组 matrix = [[10,20],[30,40],[50,60]] 扁平化一维列表
matrix = [[10,20],[30,40],[50,60]]
flat_list = [num for row in matrix for num in row]
# 集合推导
# data = [2,2,5,5,5,7,9,9] 去重得到集合
data = [2,2,5,5,5,7,9,9]
set1 = set(data)
# text = "mississippi" 提取所有不重复字符
mississippi_ = [char for char in "mississippi"]
set2 = set(mississippi_)
# 字典推导
# 1~6，数字为 key，数字 * 2 为 value 生成字典
k_in_range_ = {k: k * 2 for k in range(1, 7)}
# info = {"小明":17, "小红":22, "小刚":15}，只保留年龄≥18 的键值对
info = {"小明":17, "小红":22, "小刚":15}
v_ = {k: v for k, v in info.items() if v >= 18}
# 反转字典 d = {"a":10, "b":20, "c":30} 键值互换
d = {"a":10, "b":20, "c":30}
items_ = {v: k for k, v in d.items()}
# 生成器表达式
# 用生成器写出 1~12 每个数的平方，循环打印所有值
num_in_range_ = (num ** 2 for num in range(1, 13))
for i in num_in_range_:
    print(i)
# 对比打印 [i+1 for i in range(6)] 和 (i+1 for i in range(6)) 的类型
print(type([i+1 for i in range(6)]))
print(type((i+1 for i in range(6))))