from fastapi import FastAPI, Form

app = FastAPI(title='表单示例')
@app.post('/login')
async def login(
        username: str = Form(...,min_length=3,description='用户名'),
        password: str = Form(...,min_length=6,description='密码')
):
    if username == 'admin' and password == '123456':
        return {'code': 200, 'message': '登录成功'}
    return {'code': 400, 'message': '用户名或密码错误'}

@app.post('/register')
async def register(
        name : str = Form(...,min_length=3,description='用户名'),
        age : int = Form(18,description='年龄'),
        email : str = Form(...,description='邮箱'),
):
    if len(name) >= 2 and age >=1:
        return {'code': 200, 'message': '注册成功'}
    return {'code': 400, 'message': '用户名或年龄错误'}