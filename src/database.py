import mysql.connector
from mysql.connector import Error

class DatabaseManager:
    def __init__(self, config):
        self.config = config

    def connect(self):
        return mysql.connector.connect(**self.config)

    def fetch_all(self, query, params=None):
        connection = self.connect()
        try:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    def execute_many(self, query, rows):
        connection = self.connect()
        try:
            cursor = connection.cursor()
            cursor.executemany(query, rows)
            connection.commit()
            return cursor.rowcount
        except Error:
            connection.rollback()
            raise
        finally:
            cursor.close()
            connection.close()
