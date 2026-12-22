"""
    请求体传参 将前端传入零散的参数 封装为自定义的数据类型 大大简化后端的一些繁琐的操作

    swagger 属于WEB测试框架 而FastAPI对此框架进行了集成
"""
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel # 自定义类型的类 必须继承此类

class Student(BaseModel):
    name : str
    age : int
    classroom : str | None = "三年二班" # 如果不传入 或者传入为None 则使用默认值 "三年二班"


app = FastAPI()


@app.get("/")
def index():
    return {"msg" : "欢迎访问主页"}

@app.post("/add_student")
def add_student(stu : Student):
    return {"你添加的学生信息是" : stu}

if __name__ == "__main__":
    uvicorn.run(app = "fa_2:app")

