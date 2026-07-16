# student = dict(name = '张san',age = 19,专业= '软件工程')
# name_= student['name']
# print(name_)
# get= student.get('height', 172)
# print(get)
# student['班级'] = '软件2班'
# student.update(age = 19)
# del  student['专业']
# for k,v in student.items():
#     print(k,v)

# old_info = {"name":"李四", "age":18, "score":85}
# new_info = {"age":19, "gender":"男", "score":90}
# info_ = {**old_info, **new_info}
# print(info_)
# old_info.update(new_info)
# print(old_info)

# class_data = [
# {"name":"小明", "age":18, "score":92},
# {"name":"小红", "age":17, "score":88},
# {"name":"小刚", "age":18, "score":76}
# ]
# for i in class_data:
#     print("学生:",  i["name"], "年龄:" , i["age"], "分数:", i["score"])
#     if i["score"] > 90:
#         print(i["name"])
#     if i["name"] == "小刚":
#         i["score"] = 82
#         print(i)

words = ["苹果", "香蕉", "苹果", "橙子", "香蕉", "苹果", "葡萄"]
words_count = {}
for i in words:
    if i not in words_count:
        words_count[i] = 1
    else:
        words_count[i] += 1
print(words_count)

user = {"id":1001, "username":"test01"}
for k,v in user.items():
   if v == 1001:
        print(k,v)
   if k == "password":
        print(v)
   else:
       print("没有此用户")
user.setdefault("password", "123456")
print(user)
