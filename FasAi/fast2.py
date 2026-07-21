from fastapi import FastAPI
from fastapi.params import Query

# 创建服务实例
app = FastAPI(title="FastAPI练习服务")

# 根路径GET接口
@app.get("/")
def root():
    return {"info": "FastAPI入门示例", "status": "运行中"}

# 异步写法示例
@app.get("/async-hello")
async def async_hello():
    return {"msg": "这是异步接口"}


@app('/hello/{name}')
def hello(name: str):
    return {"msg": f"hello {name}"}

@app.get("/search")
def search(keyword: str = Query(..., min_length=1, max_length=10),
           page: int = Query(1, ge=1),
           size: int = Query(10)):
    return {
        "keyword": keyword,
        "page": page,
        "size": size,
        "msg": "查询成功"
    }