def add(a : int ,b :  int):
    return a + b

def sub(a : int ,b :  int):
    return a - b

def mul(a : int ,b :  int):
    return a * b

def div(a : int ,b :  int):
    return a / b

def square(a : int, b : int):
    return a ** b

def clean_username(name: str) -> str:
    return name.strip()

# 测试代码，只在单独运行这个文件时执行
if __name__ == "__main__":
    print(clean_username("  测试账号  "))
    print(add(1, 2))
    print(sub(1, 2))
    print(mul(1, 2))
    print(div(1, 2))
    print(square(2, 2))