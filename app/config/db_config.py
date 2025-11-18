import mysql.connector

db_config = {
    'user': 'root',         
    'password': 'JOwedlov32!',  
    'host': 'localhost',
    'database': 'flightradar'
}

def get_db_connection():
    return mysql.connector.connect(**db_config)