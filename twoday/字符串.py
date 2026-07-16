# # s = "adajpsfdajfd"
# # print(s[0])
# # print(s[0])
# # print(s[-1])
# # print(s[0:5])
# # print(s[0:-1:2])
# # s1 = "aaa"
# # s2 = "bbb"
# # print(s1+s2)
# # print(s1*3)
# # s[0] = "1"
# from os import replace
#
# # s = "adadadad"
# # text = "  hello python  "
# # print(text)
# # strip = text.strip()
# # print(strip)
# # lstrip = text.lstrip()
# # print(lstrip)
# # rstrip = text.rstrip()
# # print(rstrip)
# # str = "asdzfghjkll;'zxcvbnm,,./"
# # print(str.find("z"))
# # print(str.index("z"))
# # print(str.count("z"))
# # print(str.startswith("a"))
# # print(str.endswith("m"))
# s = "adadadad"
# # 把所有 "ad" 替换成 "nm"
# res = s.replace("ad", "nm")
# print(res)  # nmnmnmnm
# upper = s.upper()
# print(upper)
# lower = s.lower()
# print(lower)
# print(s.title())
# sentence = "张三,李四,王五"
# print(sentence.split(","))
#
# s2 = "a b c d"
# print(s2.split())
#
# lst = ["张三", "李四", "王五"]
# # 用|连接所有元素
# res = "|".join(lst)
# print(res) # 张三|李四|王五

# 输入一段文字，去除首尾空格，统计其中 "a" 出现次数
# 将字符串 I love python 全部转为大写，按空格切割成列表
# 列表 ["苹果","香蕉","橙子"] 用顿号 、 拼接成完整句子
# 判断输入内容是否全部为数字
s = input("请输入一段文字：")
print(s.strip())
s.count("a")
s1 = "I love python"
print(s1.upper())
print(s1.split(" "))
lst = ["苹果", "香蕉", "橙子"]
print("、".join(lst))
s2 = input("请输入内容：")
print(s2.isdigit())