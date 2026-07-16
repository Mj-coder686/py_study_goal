# stu1 = {'name': '小明','age': 18,"gender": "男" }
#
# stu2 = dict(name = '小红',age=17)
#
# data = dict([('name','小张')])
#
# # print(stu1)
# # print(stu2)
# # print(data)
# #
# # print(stu1['name'])
#
# # print(stu1.get('name'))
# # print(data.get('age',108))
#
# data.setdefault('age',18)
# print(data)
#
# for k,v in data.items():
#     print(k,v)
#
#
# stu1['age'] = 19
# print(stu1)
# stu1["score"] = 100
# print(stu1)
#
# stu1.update(name = '小王',age = 18)
# print(stu1)
# stu2.update({'name':'小王','age':18})
# print(stu2)
# del stu1['age']
# print(stu1)
# i = len(stu1)
# print(i)
#
# if 'name' in stu1:
#     print('存在')
# else:
#     print('不存在')

class_info = [
    {"name": "小明", "age": 18},
    {"name": "小红", "age": 17}
]
print(class_info[0]["name"])

school = {
    "一班": [
        {"name": "小明", "age": 18},
        {"name": "小红", "age": 17}
    ],
    "二班": [
        {"name": "小王", "age": 18},
        {"name": "小李", "age": 17}
    ]
}
print(school["一班"][0]["name"])