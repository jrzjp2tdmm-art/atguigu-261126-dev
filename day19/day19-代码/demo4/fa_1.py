"""
    通过代码的方式启动FastAPI项目
"""

from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    return {"msg" : "欢迎访问主页111111"}


if __name__ == "__main__":
    # host 如果写为localhost或者127.0.0.1 只能本机进行访问
    # 如果写为 0.0.0.0 表示同一个局域网内都可以访问
    # reload=True 如果代码改变了 会自动更新 属于热部署 推荐更新了代码之后手动重启服务器
    # 端口号取值范围0 ~65535 不能多个多个进程使用同一个端口 所以不能同时启动多个uvicorn服务器(除非你使用不同的端口)
    uvicorn.run(app = "fa_1:app" , host="0.0.0.0" , port=8000,reload=True)