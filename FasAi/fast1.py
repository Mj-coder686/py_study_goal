from fastapi import FastAPI


# 初始化应用
app = FastAPI()

# 定义一个根路由（GET 请求）
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI! 你的第一个接口通了！"}

# 定义一个带路径参数的路由
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query_param": q}

