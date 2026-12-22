"""
    用户模块 用于编写用户相关的功能 比如 登录 注册 等等

    prefix 前缀
    suffix 后缀
"""

from fastapi import APIRouter

# 给当前模块中的请求都加上什么前缀
user_router = APIRouter(prefix="/user" , tags = ["用户模块"] )


@user_router.get("/register")
def register():
    return {"msg" : "用户注册成功"}

@user_router.get("/login")
def login():
    return {"msg" : "用户登录"}


