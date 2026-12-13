import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

class DatabaseManager:
    def __init__(self):
        self.connection = None

    def connect(self) -> bool:
        try:
            self.connection = psycopg2.connect(
                host=os.getenv("DB_HOST", "localhost"),
                database=os.getenv("DB_NAME", "library_db"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD"),
                port=os.getenv("DB_PORT", "5432")
            )
            return True
        except Exception as e:
            print(f"Ошибка подключения к БД: {e}")
            return False

    def execute_query(self, query, params=None):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                self.connection.commit()
                return cursor
        except Exception as e:
            print(f"Ошибка SQL запроса: {e}")
            return None

    def add_textbook(self, title, inv_num, category, arrival_date, location):
        query = """
            INSERT INTO textbooks (title, inventory_number, category, arrival_date, location) 
            VALUES (%s, %s, %s, %s, %s)
        """
        self.execute_query(query, (title, inv_num, category, arrival_date, location))

    def get_all_textbooks(self):
        cursor = self.execute_query("SELECT id, title, inventory_number, category, arrival_date, location FROM textbooks")
        if cursor:
            return cursor.fetchall()
        return []