import pymysql
from DBUtils.PooledDB import PooledDB

    # 连接池配置 increased preformance and resource management
pool_config = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "test_db",
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
    "maxconnections": 10,  # 最大连接数
    "mincached": 2,        # 初始化时连接池中的连接数
    "maxcached": 5,        # 连接池中空闲连接的最大数量
    "blocking": True       # 无可用连接时是否阻塞等待（True：等待，False：报错）
}

# 创建连接池
pool = PooledDB(pymysql,** pool_config)

# 从连接池获取连接
conn = pool.connection()
cursor = conn.cursor()

# 执行操作（与普通连接一致）
cursor.execute("SELECT 1")
print(cursor.fetchone())  # 输出：{'1': 1}

# 归还连接到池（无需关闭，关闭会放回池）
conn.close()


# batch insert improve efficiency
try:
    sql = "INSERT INTO users (name, age) VALUES (%s, %s)"
    # 批量数据（列表中的元组对应每条记录）
    data = [("李四", 22), ("王五", 30), ("赵六", 27)]
    
    # 批量执行
    cursor.executemany(sql, data)
    conn.commit()
    print(f"批量插入成功，共插入 {cursor.rowcount} 条记录")

except pymysql.MySQLError as e:
    conn.rollback()
    print(f"批量插入失败：{e}")


# exception handling
# OperationlError  connection not available or timeout
# intergrityError data intergrity violation
# ProgrammingError sql syntax error
# DataErrot data tpye error