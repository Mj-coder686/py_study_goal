import requests
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
}

BASE_URL = "http://localhost:8080"

login_url = f"{BASE_URL}/api/auth/login"

# 苍穹外卖默认初始管理员账号：admin，密码：123456 (如果修改过，请改成你的)
login_data = {
    "username": "admin",
    "password": "123456"
}

try:
    # 发送登录请求 (纯 JSON 格式)
    response = requests.post(login_url, json=login_data, timeout=5)
    response.raise_for_status()

    # 拿到登录后的返回数据
    result = response.json()
    print("登录响应：", result)

    # 苍穹外卖登录成功后，数据通常包在 data 字段里，包含 token
    # 结构大概是： {"code": 1, "data": {"token": "xxx..."}}
    if result.get("code") == 200:
        admin_token = result["data"]["token"]
        print("✅ 登录成功！成功拿到 JWT Token 令牌！")
    else:
        print("❌ 登录失败，错误信息：", result.get("msg"))
        admin_token = None

except Exception as e:
    print("❌ 无法连接到本地服务，请确保你的 Java 后端已经在后台运行！错误：", e)
    admin_token = None

if admin_token:
    print("开始抓取产品列表...")
    id = 1
    products_url = f"{BASE_URL}/api/product/{id}"

    # 🌟 修复这里：加上 "Bearer " 前缀（注意 Bearer 后面有一个空格！）
    headers = {
        "Authorization": f"Bearer {admin_token}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
    }

    try:
        response = requests.get(products_url, headers=headers, timeout=5)
        response.raise_for_status()
        result = response.json()
        print("响应结果：", result)
    except Exception as e:
        print("请求出错：", e)


if admin_token:
    add_product_url = f"{BASE_URL}/api/product"
    add_data = {
        "name" : "测试商品",
        "price" : 9.9,
        "stock" : 1000,
        "status" : 1
    }
    headers = {
        "Authorization": f"Bearer {admin_token}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
    }
    try:
        response = requests.post(add_product_url, json=add_data, headers=headers, timeout=5)
        response.raise_for_status()
        result = response.json()
        print("响应结果：", result)
    except Exception as e:
        print("请求出错：", e)