# ## 综合练习题（闭包 + 装饰器 + lambda + 类型注解，难度适中）
# ## 题目1（lambda+排序，基础）
# 有列表 `users = [("张三", 22), ("李四", 16), ("王五", 25)]`
# 使用 `sorted + lambda` 按年龄从小到大排序，打印结果。
#
users = [("张三", 22), ("李四", 16), ("王五", 25)]
users.sort(key= lambda x: x[1])
print(users)
# ## 题目2（闭包基础，必写）
# 编写闭包函数 `make_power(n: int)`
# - 外层接收数字n，返回内层函数
# - 内层接收x，返回 x 的 n 次方
# 调用示例：
# ```
def make_power(n: int):
    def inner(x : int):
        return x ** n
    return inner
power = make_power(2)
print(power(5))
# pow2 = make_power(2)
# print(pow2(5)) # 25
# pow3 = make_power(3)
# print(pow3(4)) # 64
# ```
#
# ## 题目3（闭包+nonlocal 计数器）
# 写闭包计数器 `create_counter()`，不用全局变量
# 每次调用返回自增后的数字，效果：
# ```
# c = create_counter()
# print(c()) #1
# print(c()) #2
# print(c()) #3
# ```
def create_counter():
    i = 0
    def incr():
        nonlocal i
        i += 1
        return i
    return incr
counter = create_counter()
print(counter())
print(counter())
print(counter())

# ## 题目4（基础装饰器，AOP思想）
# 写日志装饰器 `logger`
# 功能：调用任意函数前打印 `【开始执行】`，函数执行完打印 `【执行结束】`
# 给下面加法函数加上装饰器测试：
# ```
# @logger
# def add(a: int, b: int) -> int:
#     return a + b
# print(add(3,7))
# ```
def logger(func):
    def wrapper(*args,**kwargs):
        print('【开始执行】')
        func1 = func(*args, **kwargs)
        print("【执行结束】")
        return func1
    return wrapper
@logger
def add(a: int, b: int) -> int:
    return a + b

print(add(3, 7))
# ## 题目5（通用装饰器，兼容任意参数）
# 改造上面的logger装饰器，使用 `*args, **kwargs`，支持多参数函数
# 测试函数：
# ```
# @logger
# def calc(a, b, c):
#     return a + b * c
# print(calc(2,3,4))
# ```
#
# 你写完代码发给我，我逐题批改+讲解错题！
@logger
def calc(a, b, c):
    return a + b * c
print(calc(2,3,4))