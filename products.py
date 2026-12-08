import pymysql

# MySQL Database Connection
con = pymysql.connect(
    host="localhost",
    user="admin",
    password="root123",
    database="eshoppy_db"
)
