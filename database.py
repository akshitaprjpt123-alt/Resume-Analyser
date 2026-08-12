import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

class Database:

    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(**DB_CONFIG)
            return self.connection
        except Error as e:
            print(e)
            return None

    def execute(self, query, values=None):

        conn = self.connect()

        if conn is None:
            return

        cursor = conn.cursor()

        if values:
            cursor.execute(query, values)
        else:
            cursor.execute(query)

        conn.commit()

        cursor.close()

        conn.close()

    def fetch(self, query):

        conn = self.connect()

        cursor = conn.cursor(dictionary=True)

        cursor.execute(query)

        data = cursor.fetchall()

        cursor.close()

        conn.close()

        return data