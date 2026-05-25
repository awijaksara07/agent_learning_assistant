import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="127xxxxx",
        user="root",
        password="xxxxxx",
        database="ai_learning_asistant_db"
    )