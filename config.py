# databaseconnection.py
import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="#Sanjanadoss11@gmail",
        database="pypro"
    )