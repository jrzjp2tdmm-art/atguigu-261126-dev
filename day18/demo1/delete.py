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

try:

    cursor = conn.cursor()


    sql = "delete from department where depid = %s"

    result = cursor.execute(sql,(11,))

    if result == 1:
        conn.commit()
    else:
        conn.rollback()
except pymysql.Error as e:
    conn.rollback()


print(result)













