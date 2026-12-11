import os
import psycopg2
from dotenv import load_dotenv
from modules.models import Textbook

load_dotenv()


class DatabaseManager:
    def __init__(self):
        self.connection = None

    def connect(self) -> bool:
        try:
            self.connection = psycopg2.connect(
                host=os.getenv("DB_HOST", "localhost"),
                database=os.getenv("DB_NAME", "polytech_library"),
                user=os.getenv("DB_USER", "postgres"),
                password=os.getenv("DB_PASSWORD"),
                port=os.getenv("DB_PORT", "5432")
            )
            return True
        except psycopg2.Error as e:
            print(f"Ошибка подключения: {e}")
            return False

    def add_textbook(self, book: Textbook) -> bool:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO books (title, number, category, date_received, building)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (book.title, book.number, book.category, book.date_received, book.building)
                )
            self.connection.commit()
            return True
        except psycopg2.errors.UniqueViolation:
            self.connection.rollback()
            print("Ошибка: Учебник с таким номером уже существует!")
            return False
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка добавления: {error}")
            return False

    def get_all_textbooks(self) -> list:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, title, number, category, date_received, building
                    FROM books ORDER BY id
                    """
                )
                rows = cursor.fetchall()
                return [Textbook(r[1], r[2], r[3], str(r[4]), r[5], r[0]) for r in rows]
        except psycopg2.Error as error:
            print(f"Ошибка получения каталога: {error}")
            return []

    def search_textbooks(self, search_type: str, search_value: str) -> list:
        columns = {
            "название": "title",
            "номер": "number",
            "категория": "category"
        }
        search_type = search_type.strip().lower()

        if search_type not in columns:
            return []

        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    f"""
                    SELECT id, title, number, category, date_received, building
                    FROM books
                    WHERE {columns[search_type]} ILIKE %s
                    ORDER BY id
                    """,
                    (f"%{search_value}%",)
                )
                rows = cursor.fetchall()
                return [Textbook(r[1], r[2], r[3], str(r[4]), r[5], r[0]) for r in rows]
        except psycopg2.Error as error:
            print(f"Ошибка поиска: {error}")
            return []

    def update_textbook_location(self, number: str, new_building: str) -> bool:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE books
                    SET building = %s
                    WHERE number = %s
                    """,
                    (new_building, number)
                )
                updated = cursor.rowcount > 0
            self.connection.commit()
            return updated
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка изменения: {error}")
            return False

    def delete_textbook(self, number: str) -> bool:
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    """
                    DELETE FROM books
                    WHERE number = %s
                    """,
                    (number,)
                )
                deleted = cursor.rowcount > 0
            self.connection.commit()
            return deleted
        except psycopg2.Error as error:
            self.connection.rollback()
            print(f"Ошибка удаления: {error}")
            return False

    # --- НОВЫЕ МЕТОДЫ ДЛЯ ОТЧЕТОВ ---
    def report_by_category(self) -> list:
        """Отчёт: сколько учебников в каждой категории."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("""
                    SELECT category, COUNT(*) 
                    FROM books 
                    GROUP BY category 
                    ORDER BY COUNT(*) DESC
                """)
                return cursor.fetchall()
        except psycopg2.Error as error:
            print(f"Ошибка отчета по категориям: {error}")
            return []

    def report_by_building(self) -> list:
        """Отчёт: сколько учебников в каждом корпусе."""
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("""
                    SELECT building, COUNT(*) 
                    FROM books 
                    GROUP BY building 
                    ORDER BY building
                """)
                return cursor.fetchall()
        except psycopg2.Error as error:
            print(f"Ошибка отчета по корпусам: {error}")
            return []