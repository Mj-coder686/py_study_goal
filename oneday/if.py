a = 10
b= 5
# if a < b or b > 1 :
#   print(a)
# else:
#   print(b)


if a == b and b < 10:
  print(1)
elif a > b and b > 10:
  print(2)
elif a < b or b != 5:
  print(3)
else:
  print(4)

age = 20
if age < 18:
  print('未cheng年')
elif 18 <= age < 60:
  print('成年')
else:
  print("老年人")


num = 10
res = '正数' if num > 0 else "非正数"
print(res)