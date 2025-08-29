import pymysql

def select_data(conn, age:int):
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM users WHERE age > %s"
            cursor.execute(sql, (age,))
            row = cursor.fetchone()
            print("Single row:", row)

            results = cursor.fetchall()
            for row in results:
                print(row)
    except Exception as e:
        print("query fail:",e)

def insert_data(conn, name:str, age:int):
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO users (name, age) VALUES (%s, %s)"
            cursor.execute(sql, (name, age))
        conn.commit()
        print("Insert successful")
    except Exception as e:
        print("Insert fail:", e)
        conn.rollback()

def update_data(conn, user_id:int, new_age:int):
    try:
        with conn.cursor() as cursor:
            sql = "UPDATE users SET age = %s WHERE id = %s"
            cursor.execute(sql, (new_age, user_id))
        conn.commit()
        print("Update successful")
    except Exception as e:
        print("Update fail:", e)
        conn.rollback()

def delete_data(conn,user_id:int):
    try:
        with conn.cursor() as cursor:
            sql = "DELETE FROM users WHERE id = %s"
            cursor.execute(sql, (user_id,))
        conn.commit()
        print("Delete successful")
    except Exception as e:
        print("Delete fail:", e)
        conn.rollback()
# 防止sql注入
# 正确：使用%s占位符
#name = "张三' OR '1'='1"
#sql = "SELECT * FROM users WHERE name = %s"
#cursor.execute(sql, (name,))  # 参数以元组传入，驱动自动转义

def create_table(conn):
    try:
        with conn.cursor() as cursor:
            sql = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100),
                age INT
            )
            """
            cursor.execute(sql)
        conn.commit()
        print("Table created successfully")
    except Exception as e:
        print("Create table fail:", e)
        conn.rollback()

def transaction_example(conn):
    try:
        with conn.cursor() as cursor:
            sql1 = "INSERT INTO users (name, age) VALUES (%s, %s)"
            sql2 = "UPDATE users SET age = age + 1 WHERE name = %s"
            cursor.execute(sql1, ("Alice", 30))
            cursor.execute(sql2, ("Alice",))
        conn.commit()
        print("Transaction successful")
    except Exception as e:
        print("Transaction fail:", e)
        conn.rollback()



if __name__ == "__main__":
    config={
        "host":"localhost",
        "user":"root",
        "password":"Hc@12345",
        "database":"test_db",
        "port":3306,
        "cursorclass":pymysql.cursors.DictCursor

    }

    try:
        conn =pymysql.connect(**config)
        cursor = conn.cursor()
        print("mysql connection:",conn)
        select_data(conn,18)
    except Exception as e:
        print("connect mysql fail:",e)
    
    finally:
        if 'conn' in locals()and conn.open:
            conn.close()
            print("mysql connection closed")


