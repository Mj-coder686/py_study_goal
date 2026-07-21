import requests
# 📋 练习任务：名人名言抓取与保存小工具
# 【背景】
# 互联网上有一个专门供开发者测试使用的“名人名言” API 接口：
# [https://api.quotable.io/random](https://api.quotable.io/random)
# （只要访问这个网址，它就会随机返回一句英文名言、作者和标签的 JSON 数据）。
import urllib3

# 1. 关掉控制台烦人的安全警告
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. 换成国内更稳定的接口
url = "https://jsonplaceholder.typicode.com/posts"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36'
}
try:
    response = requests.get(url, headers=headers, timeout=5, verify=False)
    print(response.status_code)
    data = response.json()

    # 我们取出第一篇文章（索引为 0 的那篇文章）
    first_article = data[0]
    print(first_article)
    first_article_title = first_article['title']
    first_article_content_ = first_article['body']
    with open("quotes.txt", "w", encoding="utf-8") as file:
        file.write(f"{first_article_title}\n{first_article_content_}")
except requests.exceptions.Timeout:
    print("请求超时，请检查网络")
except requests.exceptions.ConnectionError:
    print("请求失败，请检查接口")
except requests.exceptions.HTTPError:
    print("请求错误，请检查接口")
# 【你的任务目标】
# 写一个 Python 脚本，去这个接口抓取一句随机名言，解析出“名言内容”和“作者”，然后把它优雅地保存到电脑的 quotes.txt 文件中。
#
# 【通关要求（核心知识点检查）】
#
# 伪装身份：必须带上 headers，里面要包含 User-Agent（伪装成 Chrome 浏览器）。
#
# 安全气囊：必须使用 try-except 块包裹请求，设置 timeout=5。由于你开着全局代理，记得在请求里加上 verify=False 规避证书错误。
#
# 数据解析：使用 .json() 方法把返回的数据转为 Python 字典，并提取出 content（名言）和 author（作者）。
#
# 麦当劳式文件写入：使用 with open("quotes.txt", "w", encoding="utf-8") as file:（注意：因为名言是纯文本，所以这里用代表写入文本的 "w" 模式，而不是图片的 "wb" 哦！），把名言格式化后写进去。