def a():
    print("a_before")
    b()
    print("a_after")
def b():
    print("b_before")
    c()
    print("b_after")
def c():
    print("c_before")
    print("c_after")

a()


def area(height,width):
    return height * width / 2
print(area(10,20))

def queryyuanyin(s):
    num = 0
    for i in s:
        if i in "aeiou":
            num += 1
    return  num
print(queryyuanyin("hello"))

def queryMaxandMinandpingjun(lst):
    max1 = max(lst)
    min1 = min(lst)
    pingjun = sum(lst) / len(lst)
    return round(max1,1), round(min1,1), round(pingjun,1)
print(queryMaxandMinandpingjun([1,2,3,4,5,6,7,8,9,10]))