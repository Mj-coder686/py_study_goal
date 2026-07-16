import requests
# # 全局设置
# session = requests.Session()
# session.headers.update({
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'})
# r = requests.get('https://www.baidu.com')
# # 单次设置
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36 Edg/150.0.0.0'}
# url1 = "https://www.bilibili.com/"
# get = requests.get(url1, headers=headers)
# print(get.json)
#
# url2 = 'https://jwc.whpu.edu.cn/'
# whpu = requests.get(url2)
# whpu.encoding = 'utf-8'
# print(whpu.json)
#
# url3 = 'http://localhost/#/login'
# login = requests.get(url3)
# print(login.json)

# # 1. 目标地址：这是一个专门用来测试的免费文章 API
# url = "https://jsonplaceholder.typicode.com/posts"
#
# # 2. 我们想筛选出用户 ID 为 1 的文章，所以把筛选条件写成字典
# my_params = {
#     "userId": 1
# }
#
# # 3. 发送 GET 请求，并带上参数 params
# response = requests.get(url, params=my_params)
#
# # 4. 打印出最终拼接好的 URL
# print("拼接后的完整网址：", response.url)
#
# # 5. 打印出服务器返回的前 200 个字符看看内容
# print("\n返回的部分内容：")
# print(response.text[:200] + "...")
# if response.status_code == 200:
#     print("请求成功！")
# else:
#     print("请求好像出问题了。")
import requests

# 找一张图片的网址（这是一张测试用的图片）
image_url = "https://httpbin.org/image/png"

# 发送请求获取图片
response = requests.get(image_url)

# 确保请求成功
if response.status_code == 200:
    # 使用 Python 的文件操作，以 'wb'（写入二进制）模式打开/创建一个本地文件
    with open("my_downloaded_image.png", "wb") as file:
        # 将 response.content（图片的二进制数据）写入文件
        file.write(response.content)
    print("图片下载成功，已保存为 'my_downloaded_image.png'！")
else:
    print("图片下载失败，状态码：", response.status_code)


# import requests
# # 拼接后的完整网址： https://jsonplaceholder.typicode.com/posts?userId=1
# # 我们访问一个会返回 JSON 格式数据的测试接口
# url = "https://jsonplaceholder.typicode.com/posts/1" # 获取 ID 为 1 的单篇文章
#
# response = requests.get(url)
#
# print("==== 1. 检查状态码 ====")
# print("状态码是:", response.status_code)
# if response.status_code == 200:
#     print("请求成功！")
# else:
#     print("请求好像出问题了。")
#
# print("\n==== 2. 使用 .text 获取原始字符串 ====")
# print("数据类型:", type(response.text))
# print("内容:", response.text)
#
# print("\n==== 3. 使用 .json() 自动转为 Python 字典 ====")
# data = response.json()  # 这一步直接转成了 Python 字典！
# print("数据类型:", type(data))
# print("现在可以直接通过 Key 取值了：")
# print("文章标题 (title):", data["title"])
# print("文章内容 (body):", data["body"])
# print(data)