"""
    路径参数
"""
from fastapi import FastAPI
import uvicorn as u

app = FastAPI()


@app.get("/")
def index():
    return {"msg" : "主页"}

@app.get("/goods/{goods_id}")
def goods(goods_id : int):
    return {"你传入的商品编号是：" : goods_id}

@app.get("/a/{b}/c/{d}/e")
def test_pram(b : int , d : bool):
    return {"你传入的数据b" : b , "你传入的数据d" : d}


if __name__ == "__main__":
    u.run(app = "fa_2:app")
    # print(int("abc"))
