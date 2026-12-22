"""
    查询参数 通过在地址栏请求路径之后拼接的方式进行书写
    拼接格式  路径?参数名=参数值&参数名=参数值&参数名=参数值……
"""
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    return {"msg" : "欢迎访问主页"}


@app.get("/goods")
def goods(a : int = 100 , b : int = 200  , c : bool = False):
    return {"参数a" : a , "参数b" : b , "参数c" : c}

if __name__ == "__main__":
    uvicorn.run(app = "fa_1:app")
