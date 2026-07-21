from fastapi import FastAPI, Path, HTTPException

app = FastAPI()

# 🔮 模拟数据库中的用户表（Key 是用户 ID，Value 是用户信息）
# 真实开发中，这些数据是通过 SQL 从 MySQL 里面查出来的
FAKE_DATABASE = {
    1: {"username": "张三", "age": 20, "major": "计算机科学"},
    2: {"username": "李四", "age": 21, "major": "电子信息工程"},
    3: {"username": "王五", "age": 22, "major": "软件工程"}
}


@app.get("/users/{user_id}")
def get_user_by_id(
        # 路径参数校验：ID 必须大于 0
        user_id: int = Path(..., gt=0, description="要查询的用户ID")
):
    print("======== 进来了！当前收到的 user_id 是:", user_id, "类型是:", type(user_id))
    # 1. 模拟去数据库里查数据（Java 里的 userMapper.selectById(user_id)）
    user_info = FAKE_DATABASE.get(user_id)

    # 2. 健壮性校验：如果数据库里压根没这个人
    # 相当于 Java 里的 if (user == null) { throw new UserNotFoundException(...) }
    if user_info is None:
        raise HTTPException(status_code=404, detail=f"你要找的 ID 为 {user_id} 的用户不存在！")

    # 3. 查到了，就把从数据库里捞出来的真实数据返回给前端
    return {
        "code": 200,
        "message": "查询成功",
        "data": user_info  # 👈 此时返回的就不是复读机了，而是真实的数据库内容！
    }