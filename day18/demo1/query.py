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


# 第四步 发送SQL
sql = "SELECT * FROM department limit 3"


# 第五步 发送SQL并且获取结果

result = cursor.execute(sql)

# 打印结果
print("数据总条数:" ,result)

print("所有的数据：",cursor.fetchall())
# print("第一条数据：",cursor.fetchone())
# print("前三条数据：",cursor.fetchmany(3))

# 先用后关 后用先关
cursor.close()
conn.close()










