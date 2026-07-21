from fastapi import FastAPI, Form, UploadFile

app = FastAPI()

@app.post("/upload/doc")
async def upload_doc(
    session_id: str = Form(..., min_length=6),
    file: UploadFile | None = None  # 给默认None，消除语法报错
):
    if file:
        content = await file.read()
        preview = content.decode("utf-8")[:200]
        return {"session_id": session_id, "filename": file.filename, "preview": preview}
    return {"session_id": session_id, "msg": "未上传文件"}