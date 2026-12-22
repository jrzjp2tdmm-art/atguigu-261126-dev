"""
    路径参数的代码书写顺序问题
"""

from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    return {"msg" : "主页"}

@app.get("/goods/info")
def goods_info():
    return {"msg" : "商品详细信息"}

@app.get("/goods/{goods_id}")
def goods(goods_id):
    return {"goods_id" : goods_id}



if __name__ == "__main__":
    uvicorn.run(app = "fa_3:app")