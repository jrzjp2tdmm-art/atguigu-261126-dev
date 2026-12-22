"""
    第一个FastAPI项目

    分析请求的url路径 ：
    http://www.baidu.com

    http 属于超文本传输协议
    www 万维网固定开头
    baidu 域名 底层会通过DNS 域名解析系统将域名解析为对应的IP地址
    com 固定格式 cn  net 等等


    http://127.0.0.1:8000/abc
    uvicorn 这个服务器软件默认使用8000端口

    请求方式：
        get 通过浏览器地址栏发送
        post 不能浏览器地址栏发送
            form表单
            请求工具 swagger(FastAPI继承了此测试框架) postman

"""
from fastapi import FastAPI

app = FastAPI() # fastapi核心对象


@app.get("/abc")
def index():
    return {"msg" :"欢迎访问我的第一个网页"} # 在后端是字典 在前端属于JSON  JSON可以暂时简单的理解为键值对格式的数据 大多数是字符串
