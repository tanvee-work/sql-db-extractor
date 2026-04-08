import mysql.connector

def db_conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="file_storage"
    )