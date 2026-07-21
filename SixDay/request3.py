import requests

# 1. 定义本地项目地址
BASE_URL = "http://localhost:8080"

# 🌟 2. 核心练习：创建一个会话 session 对象
session = requests.Session()

# 🌟 3. 练习将基础请求头“定死”在 session 里 (这样之后所有请求都会默认带上它)
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
})

# ==================== 第一步：登录获取 Token ====================
login_url = f"{BASE_URL}/api/auth/login"
login_data = {
    "username": "admin",
    "password": "123456"
}

try:
    print("【步骤一】发送登录请求...")
    # 🌟 4. 注意：这里改用 session.post，它会自动带上我们定死的 User-Agent
    response = session.post(login_url, json=login_data, timeout=5)
    response.raise_for_status()

    result = response.json()
    if result.get("code") == 200:
        admin_token = result["data"]["token"]
        print("✅ 登录成功！成功拿到 JWT Token 令牌！")

        # 🌟 5. 核心大招：把拿到的 Token 直接在 session 头里定死！
        # 只要这一行执行了，以后用 session 发送的任何请求都会默认塞上 'Authorization'，无需你再手动传
        session.headers.update({
            "Authorization": f"Bearer {admin_token}"
        })
        print("🔑 Token 已永久更新绑定至当前 session 对象中！")

    else:
        print("❌ 登录失败：", result.get("msg"))
        admin_token = None

except Exception as e:
    print("❌ 登录异常：", e)
    admin_token = None

# ==================== 第二步：利用 Session 查询商品（GET） ====================
if admin_token:
    print("\n【步骤二】开始抓取产品列表...")
    id = 1
    products_url = f"{BASE_URL}/api/product/{id}"

    try:
        # 🌟 6. 极致爽点：这里我们只传了 url，没有 headers 参数！
        # 因为我们已经在 session 里定死了 User-Agent 和 Authorization，它会自动帮我们带过去！
        response = session.get(products_url, timeout=5)
        response.raise_for_status()

        print("✅ 查询成功！响应结果：", response.json())
    except Exception as e:
        print("❌ 查询请求出错：", e)

# ==================== 第三步：利用 Session 添加商品（POST） ====================
if admin_token:
    print("\n【步骤三】开始向本地添加一个测试商品...")
    add_product_url = f"{BASE_URL}/api/product"
    add_data = {
        "name": "Session特供商品",
        "price": 99.9,
        "stock": 88,
        "status": 1
    }

    try:
        # 🌟 7. 同样不传 headers 参数，直接发 JSON 数据！
        response = session.post(add_product_url, json=add_data, timeout=5)
        response.raise_for_status()

        print("✅ 添加商品成功！响应结果：", response.json())
    except Exception as e:
        print("❌ 添加请求出错：", e)