# def add(a : int, b : int) -> int:
#     return a + b
# print(add(1, 2))
# i : int = add("1", "2")
# print(i)
# print(type(i))

def user_filter(func):
    def wrapper(uid: int | str, name: str):
        # 前置：参数清洗、校验（AOP前置通知）
        # 清洗用户名空格
        clean_name = name.strip()
        if not clean_name or not uid:
            print("用户ID或用户名不能为空！")
            return None
        # 执行原业务函数（对应 pjp.proceed()）
        result = func(uid, clean_name)
        # 后置：统一打印日志
        print(f"用户数据拼接完成：{result}")
        return result
    return wrapper

# 业务函数：只负责拼接，不用管校验清洗
@user_filter
def build_user_info(uid: int, username: str) -> str:
    return f"用户编号：{uid}，昵称：{username}"

# 测试
print(build_user_info(1001, "  小明  "))
print(build_user_info("", ""))