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
        if not self.connection:
            print("Нет подключения к БД.")
            return None
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params)
                self.connection.commit()
                return cursor
        except Exception as e:
            print(f"Ошибка SQL запроса: {e}")
            self.connection.rollback()
            return None

    def add_textbook(self, title, inv_num, category, arrival_date, location):
        query = """
            INSERT INTO books (title, number, category, date_received, building, location) 
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        return self.execute_query(query, (title, inv_num, category, arrival_date, location, location))

    def get_all_textbooks(self):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("SELECT id, title, number, category, date_received, building, location FROM books")
                return cursor.fetchall()
        except Exception as e:
            print(f"Ошибка при получении списка: {e}")
            return []

    def delete_textbook(self, inv_num):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("DELETE FROM books WHERE number = %s", (inv_num,))
                self.connection.commit()
                return cursor.rowcount > 0
        except Exception as e:
            print(f"Ошибка при удалении: {e}")
            self.connection.rollback()
            return False

    def update_textbook_location(self, inv_num, new_location):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("UPDATE books SET location = %s, building = %s WHERE number = %s",
                               (new_location, new_location, inv_num))
                self.connection.commit()
                return cursor.rowcount > 0
        except Exception as e:
            print(f"Ошибка при обновлении: {e}")
            self.connection.rollback()
            return False