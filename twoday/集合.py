# # s1 = {1,2,3,4,5}
# # print(s1)
# #
# # list1 = [1,2,3,4,5]
# # s2 = set(list1)
# # print(s2)
# # print(type(s2))
# #
# # s3 = {1,2,3,4,5,5,5,5,5}
# # print(s3)
# #
# # empty_set = set()
# # print(empty_set)
# # print(type(empty_set))
# #
# # empty_dict = {}
# # print(empty_dict)
# # print(type(empty_dict))
#
# s1 = {1,2,3,4,5}
# s1.add(6)
# print(s1)
# s1.add(2)
# print(s1)
# s2 = {1,2}
# s2.update([3,4,5], {6,7},"ab")
# print(s2)
#
# s = {1,2,3,4,5}
# s.remove(1)
# print(s)
# s.discard(2)
# print(s)
# s.discard(6)
# print(s)
# pop = s.pop()
# print(pop)
# print(s)
#
# clear = s.clear()
# print(clear)
# print(s)

a = {3,4}
b = {3,4,5,6}
# print(a & b)
# print(a.intersection(b))
#
# print(a | b)
# print(a.union(b))
#差集
# print(a - b)
# print(a.difference(b))
#
# print(a ^ b)
# print(a.symmetric_difference(b))

# print(a <= b)
# print(a.issubset(b))
#
# print(b >= a)
# print(b.issuperset(a))
# # 完全包含但不完全相同
# print(a < b)


data = [11,22,22,33,44,44,44,55]
s = set(data)
print(s)
s.add(66)
s.discard(11)
num_ = {num for num in s if  num > 30}
print(num_)

class1 = {"小明","小红","小刚","小丽"}
class2 = {"小红","小李","小刚","小张"}

print(class1 & class2)
print(class1 | class2)
print(class1 - class2)



msg = "abacbdabce"

dict = {}
for msg in msg:
    dict[msg] = dict.get(msg,0) + 1
print(dict)

char_ = {num for num, char in dict.items() if char == 1}
print(char_)