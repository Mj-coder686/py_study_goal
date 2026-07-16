# # 列表推导式 []
# # 基础遍历
# range_ = [num for num in range(1, 10)]
# print(range_)
# # 对每个元素做运算
# res1 = [num * num for num in range(1, 10)]
# print(res1)
# in_range_ = [num ** 2 for num in range(1, 10)]
# print(in_range_)
# num_in_range_ = [num + 2 for num in range(1, 10)]
# print(num_in_range_)
# # 加 if 过滤（只留满足条件的数据
# res2 = [num for num in range(1, 10) if num % 2 == 0]
# # 表达式带三元 if-else（过滤写前面）
# res3 = [num * num if num % 2 == 0 else num + 2 for num in range(1, 10)]
# print(res3)
# # 双层循环推导
# res4 = [m * n for m in range(1, 10) for n in range(1, 10)]
# print(res4)

# #集合 推导式 {}
# data = [1,1,2,2,3,3,3]
# # 自动去重
# print(set(data))
# res = {num for num in data}
# print(res)

# 字典推导式 {k:v}
# 语法：{key表达式:value表达式 for k,v in 可迭代对象 if 条件}
# 示例 1 数字做键，平方做值
range_ = {i: i ** 2 for i in range(1, 10)}
print(range_)
# 示例 2 筛选字典中符合条件的数据
old = {"a": 10, "b": 20, "c": 30}
v_ = {k: v for k, v in old.items() if v > 15}
print(v_)

# 示例 3 键值互换
origin = {"x": 1, "y": 2}
items_ = {v: k for k, v in origin.items()}
print(items_)


# 生成器表达式 () 不一次性存全部数据，节省内存
range_ = (num for num in range(1, 10))
print(type(range_))
print(range_)
for i in range_:
    print(i)