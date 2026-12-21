"""
    CRUD 增删改查
"""
# 第一步 导入pymysql
import pymysql

# 第二步 获取连接对象 如果此连接不为None 即表示顺利连接
conn = pymysql.connect(
    host="localhost", # 主机地址 127.0.0.1(回环地址) 和 localhost都表示本机
    user= "root",
    passwd= "9999",
    database = "ai1126",
    charset="utf8mb4"
)

# 第三步 通过连接对象获取游标对象 cursor 游标对象属于发送SQL和过去MySQL执行结果的对象
# 通俗比喻 Python 和 MySQL之间 发送SQL语句和接收结果的中间人

cursor = conn.cursor()


# sql = "insert into department values(8 , '信息科技部')"
# result = cursor.execute(sql) # 受影响行数

sql = "insert into department(depname) values( %s)"
result= cursor.execute(sql,('财务部',))


# pymysql默认将增删改都封装为事务  所以需要手动提交   通过连接对象提交
conn.commit()

print(result)









