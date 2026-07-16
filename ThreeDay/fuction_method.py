def add(a,d):
    print(sum( a, d))


add([1,2,3],4)


def show(name ,age):
    print("name:",name,"age:",age)

show("zhangsan",18)
show(age=18,name="lisi")

# 正确写法
def power(num, n=2):
    """
    jdak
    :param num:
    :param n:
    :return:
    """
    return num ** n
help( power)
print(power(4))
print(power(4, 3))



def sum_all(*args):
    return sum(args)
print(sum_all(1,2,3,4,5))