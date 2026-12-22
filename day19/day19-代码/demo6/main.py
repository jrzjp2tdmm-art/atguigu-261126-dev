"""
    主模块
        子模块：
            用户模块
            商品模块
            ……
"""

from fastapi import FastAPI
from user import user_router
from goods import  goods_router
import uvicorn

app= FastAPI(title="xxx系统")


# 集成子模块
app.include_router(goods_router)
app.include_router(user_router)

@app.get("/")
async def root():
    return {"message": "主页"}

if __name__ == "__main__":
    uvicorn.run(app = "main:app")







