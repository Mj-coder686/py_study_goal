# num = 100
#
# def getnum():
#     global num
#     num = 100000
#     print(num)
#
# getnum()
# def addnum(i):
#     i += num
#     return  i
# print(addnum(10))
# print(num)

def pretice(*data,**kwargs):
    maxnum = max(data)
    minnum = min(data)
    data_ = sum(data) / len(data)
    if kwargs.get("round") is not None:
        data_ = round(data_,kwargs.get("round"))
    return maxnum,minnum,data_

print(pretice(1,2,3,4,5,6,7,8,10,round= 1))

def add(x,y):
    return x + y

def calc(x,y,oper):
    return oper(x, y)

calc(1,2,add)

x_y = lambda x, y: x + y
print(x_y(1,2))

data_list = [1,2,3,4,5,6,7,8,9,10]
data_list.sort(reverse= True)

print(data_list)


char_list = ["aa","bbbb","ccccc","dddddd","eddddddd","fffffff"]
char_list.sort(key= lambda x:len(x),reverse= True)
print(char_list)
