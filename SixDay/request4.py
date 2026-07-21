import requests

session = requests.session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36"
})
url = "https://jsonplaceholder.typicode.com/posts"
response = session.get(url)
with open ("quotes.txt", "w", encoding="utf-8") as file:
    file.write(response.text)

with open ('a.xlsx' , 'w' ) as file:
    file.write(response.text)

with open ('a.png' , 'w' ) as file:
    file.write(response.text)